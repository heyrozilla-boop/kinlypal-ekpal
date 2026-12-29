"""In-process integration tests for EkPal.in & KinlyPal.com backend API and static serving."""

from io import BytesIO
from pathlib import Path
import json
import tempfile
import unittest

import server


class MockSocket:
    """Minimal socket shim for exercising BaseHTTPRequestHandler in-process."""

    def __init__(self, raw_request: bytes) -> None:
        self._rfile = BytesIO(raw_request)
        self._wfile = BytesIO()

    def makefile(self, mode: str, *args, **kwargs):
        return self._rfile if "r" in mode else self._wfile

    def sendall(self, data: bytes) -> None:
        self._wfile.write(data)

    def close(self) -> None:
        return None


def dispatch_request(method: str, path: str, body=None, headers=None):
    """Invoke PlatformHandler directly without opening a TCP socket."""
    hdrs = dict(headers or {})
    payload = b""
    if body is not None:
        payload = json.dumps(body).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
        hdrs["Content-Length"] = str(len(payload))

    host = hdrs.pop("Host", "127.0.0.1:8000")
    lines = [f"{method} {path} HTTP/1.1", f"Host: {host}"]
    for k, v in hdrs.items():
        lines.append(f"{k}: {v}")
    raw = ("\r\n".join(lines) + "\r\n\r\n").encode("utf-8") + payload

    sock = MockSocket(raw)
    server.PlatformHandler(sock, ("127.0.0.1", 0), None)
    resp_bytes = sock._wfile.getvalue()
    head, _, resp_body = resp_bytes.partition(b"\r\n\r\n")
    status_line = head.decode("utf-8", errors="replace").splitlines()[0]
    status_code = int(status_line.split(" ", 2)[1])
    return status_code, resp_body.decode("utf-8", errors="replace")


class ServerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        server.DATA_DIR = Path(self.tmp.name)
        server.DB_PATH = server.DATA_DIR / "test_platform.db"
        server.init_db()

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_public_site_static_and_booking_flow(self) -> None:
        status, html = dispatch_request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("EkPal", html)

        status, cards_html = dispatch_request("GET", "/cards.html")
        self.assertEqual(status, 200)
        self.assertIn("KinlyPal", cards_html)

        status, cfg_js = dispatch_request("GET", "/config-default.js")
        self.assertEqual(status, 200)
        self.assertIn("EKPAL_DEFAULT_CONFIG", cfg_js)

        status, exp_js = dispatch_request("GET", "/explainers.js")
        self.assertEqual(status, 200)
        self.assertIn("createExplainerPlayer", exp_js)

        status, slide_bytes = dispatch_request("GET", "/images/slide-1.jpg")
        self.assertEqual(status, 200)
        self.assertTrue(len(slide_bytes) > 1000)

        status, cat_bytes = dispatch_request("GET", "/images/cat-hospital-1.jpg")
        self.assertEqual(status, 200)
        self.assertTrue(len(cat_bytes) > 1000)

        status, raw = dispatch_request("GET", "/api/site")
        self.assertEqual(status, 200)
        cfg = json.loads(raw)["config"]
        self.assertEqual(cfg["brands"]["in"]["domain"], "ekpal.in")
        self.assertEqual(cfg["brands"]["global"]["domain"], "kinlypal.com")
        self.assertEqual(cfg["navLabels"]["en"]["categories"], "Service Guide")
        self.assertEqual(len(cfg["categories"]), 6)

        status, raw = dispatch_request(
            "POST",
            "/api/bookings",
            body={
                "brand": "kinlypal.com",
                "fullName": "Amit Kumar",
                "contact": "+919800000001",
                "cityCountry": "Noida",
                "ageGroup": "senior",
                "serviceMode": "intro-call",
                "planId": "nri-parents",
                "preferredLanguage": "Hindi & English",
                "notes": "Demo inquiry",
            },
        )
        self.assertEqual(status, 201)
        self.assertTrue(json.loads(raw)["ok"])

        status, nl_raw = dispatch_request(
            "POST",
            "/api/newsletter",
            body={
                "brand": "ekpal.in",
                "name": "Priya Nair",
                "email": "priya@example.com",
                "phone": "+919800000002",
                "preferredLanguage": "Hindi",
            },
        )
        self.assertEqual(status, 201)
        self.assertTrue(json.loads(nl_raw)["ok"])

    def test_admin_auth_cms_update_and_pin_rotation(self) -> None:
        status, _ = dispatch_request("GET", "/api/admin/bookings")
        self.assertEqual(status, 401)

        status, raw = dispatch_request("POST", "/api/admin/login", body={"pin": "1234"})
        self.assertEqual(status, 200)
        token = json.loads(raw)["token"]
        headers = {"X-Admin-Token": token}

        status, raw = dispatch_request("GET", "/api/site")
        cfg = json.loads(raw)["config"]
        self.assertEqual(cfg["brands"]["global"]["heroBadgeEn"], "For the Global Audience")
        cfg["brands"]["global"]["heroBadgeEn"] = "Updated Global Badge"
        cfg["navLabels"]["en"]["categories"] = "Updated Guide"
        status, raw = dispatch_request("PUT", "/api/admin/site", body={"config": cfg}, headers=headers)
        self.assertEqual(status, 200)
        saved_cfg = json.loads(raw)["config"]
        self.assertEqual(saved_cfg["brands"]["global"]["heroBadgeEn"], "Updated Global Badge")
        self.assertEqual(saved_cfg["navLabels"]["en"]["categories"], "Updated Guide")

        status, subs_raw = dispatch_request("GET", "/api/admin/subscribers", headers=headers)
        self.assertEqual(status, 200)
        subs_data = json.loads(subs_raw)
        self.assertIn("subscribers", subs_data)
        self.assertIn("logs", subs_data)

        status, _ = dispatch_request("POST", "/api/admin/pin", body={"newPin": "5678"}, headers=headers)
        self.assertEqual(status, 200)

        status, _ = dispatch_request("POST", "/api/admin/login", body={"pin": "1234"})
        self.assertEqual(status, 401)
        status, _ = dispatch_request("POST", "/api/admin/login", body={"pin": "5678"})
        self.assertEqual(status, 200)

    def test_seo_routes_brand_files_and_redirect(self) -> None:
        pledge = "100% Strictly Non-Intimate · Non-Physical · Platonic Companionship"
        routes = [
            "/full-day-buddy",
            "/bazaar-buddy",
            "/companion-buddy",
            "/coffee-buddy",
            "/lunch-buddy",
            "/dinner-buddy",
            "/movie-buddy",
            "/weekend-buddy",
            "/holiday-buddy",
            "/tour-and-vacation-buddy",
            "/nri-delhi-ncr-bookings",
        ]
        for host, brand, email, other_email in (
            ("ekpal.in", "EkPal", "hello@ekpal.in", "hello@kinlypal.com"),
            ("kinlypal.com", "KinlyPal", "hello@kinlypal.com", "hello@ekpal.in"),
        ):
            for route in routes:
                status, html = dispatch_request("GET", route, headers={"Host": host})
                self.assertEqual(status, 200, f"{host}{route}")
                self.assertIn(pledge, html)
                self.assertIn(f"<h1>", html)
                self.assertIn("Who it's for", html)
                self.assertIn("Where &", html)
                self.assertIn("How it works", html)
                self.assertIn("FAQ", html)
                self.assertIn('"@type": "Service"', html)
                self.assertIn('"@type": "FAQPage"', html)
                self.assertIn(f'rel="canonical" href="https://{host}{route}"', html)
                self.assertIn('hreflang="en"', html)
                self.assertIn('hreflang="x-default"', html)
                if host == "ekpal.in":
                    self.assertIn('hreflang="hi"', html)
                self.assertNotIn("Real Human Companionship", html)
                self.assertIn("SpeakableSpecification", html)
                self.assertIn(brand, html)
                self.assertIn(email, html)
                self.assertNotIn(other_email, html)
                for other in routes:
                    self.assertIn(f'href="{other}"', html)
                if host == "kinlypal.com":
                    self.assertNotRegex(html, r"[\u0900-\u097F]")
                    self.assertIn("abroad", html.lower())
                else:
                    self.assertIn("Delhi", html)

            status, robots = dispatch_request("GET", "/robots.txt", headers={"Host": host})
            self.assertEqual(status, 200)
            self.assertIn(f"Sitemap: https://{host}/sitemap.xml", robots)
            self.assertIn("Disallow: /admin", robots)

            status, sitemap = dispatch_request("GET", "/sitemap.xml", headers={"Host": host})
            self.assertEqual(status, 200)
            self.assertIn(f"https://{host}/stories.html", sitemap)
            self.assertIn(f"https://{host}/blog", sitemap)
            for route in routes:
                self.assertIn(f"https://{host}{route}", sitemap)
            if host == "ekpal.in":
                self.assertIn("https://ekpal.in/?lang=hi", sitemap)
                self.assertIn("https://ekpal.in/blog/delhi-ncr-coffee-buddy-hindi", sitemap)
                self.assertIn('hreflang="hi"', sitemap)
            else:
                self.assertIn(
                    "https://kinlypal.com/blog/arrange-companion-for-elderly-parent-delhi-ncr-while-living-abroad",
                    sitemap,
                )
                self.assertNotRegex(sitemap, r"[\u0900-\u097F]")

            status, llms = dispatch_request("GET", "/llms.txt", headers={"Host": host})
            self.assertEqual(status, 200)
            self.assertIn(pledge, llms)
            self.assertIn(email, llms)

            status, home = dispatch_request("GET", "/", headers={"Host": host})
            self.assertEqual(status, 200)
            self.assertIn(f'rel="canonical" href="https://{host}/"', home)
            self.assertIn(email, home)
            self.assertIn("Strictly Non-Intimate Human Companionship", home)
            self.assertIn("SIT TOGETHER. BE HEARD. NEVER FEEL ALONE.", home)
            self.assertRegex(home, r"<h1[^>]*>[^<]+</h1>")
            self.assertIn("Buddy Services", home)
            self.assertIn("CHARDHAM & INDIA TOUR BUDDY", home)
            if host == "kinlypal.com":
                self.assertIn("K I N L Y P A L · Strictly Non-Intimate Human Companionship", home)
                self.assertIn("people abroad", home.lower())
            else:
                self.assertIn("E K P A L · Strictly Non-Intimate Human Companionship", home)
                self.assertIn("Delhi NCR", home)

            status, stories = dispatch_request("GET", "/stories.html", headers={"Host": host})
            self.assertEqual(status, 200)
            self.assertIn(f'rel="canonical" href="https://{host}/stories.html"', stories)
            self.assertIn("HUMAN STORIES ACROSS DELHI-NCR", stories)
            self.assertRegex(stories, r"<h1[^>]*>[^<]+</h1>")

            status, stories_alias = dispatch_request("GET", "/stories", headers={"Host": host})
            self.assertEqual(status, 200)
            self.assertIn("Stories &amp; Community Feedback", stories_alias)
            if host == "kinlypal.com":
                self.assertNotRegex(home, r"[\u0900-\u097F]")
                self.assertNotRegex(stories, r"[\u0900-\u097F]")

        status, _ = dispatch_request("GET", "/vacation-buddy", headers={"Host": "ekpal.in"})
        self.assertEqual(status, 301)

        status, hi_html = dispatch_request("GET", "/full-day-buddy?lang=hi", headers={"Host": "ekpal.in"})
        self.assertEqual(status, 200)
        self.assertIn("फुल-डे साथी", hi_html)
        self.assertIn('rel="canonical" href="https://ekpal.in/full-day-buddy?lang=hi"', hi_html)
        self.assertIn('hreflang="hi"', hi_html)
        self.assertIn('lang="hi"', hi_html)

        status, hi_home = dispatch_request("GET", "/?lang=hi", headers={"Host": "ekpal.in"})
        self.assertEqual(status, 200)
        self.assertIn("एकपाल · पूर्णतः नॉन-इंटिमेट मानवीय संगति", hi_home)
        self.assertIn('rel="canonical" href="https://ekpal.in/?lang=hi"', hi_home)

        status, kin_hi = dispatch_request("GET", "/full-day-buddy?lang=hi", headers={"Host": "kinlypal.com"})
        self.assertEqual(status, 200)
        self.assertNotRegex(kin_hi, r"[\u0900-\u097F]")

        status, blog = dispatch_request("GET", "/blog", headers={"Host": "ekpal.in"})
        self.assertEqual(status, 200)
        self.assertIn("<h1>EkPal Blog</h1>", blog)
        status, hi_blog = dispatch_request("GET", "/blog/delhi-ncr-coffee-buddy-hindi", headers={"Host": "ekpal.in"})
        self.assertEqual(status, 200)
        self.assertIn("कॉफ़ी साथी कैसे बुक करें", hi_blog)
        self.assertIn('hreflang="en"', hi_blog)

        status, key_body = dispatch_request(
            "GET", "/fab074c290f50798a742824f8d1f93ab.txt", headers={"Host": "ekpal.in"}
        )
        self.assertEqual(status, 200)
        self.assertIn("fab074c290f50798a742824f8d1f93ab", key_body)

        status, _ = dispatch_request("GET", "/", headers={"Host": "www.ekpal.in"})
        self.assertEqual(status, 301)
        status, _ = dispatch_request("GET", "/coffee-buddy?lang=hi", headers={"Host": "www.kinlypal.com"})
        self.assertEqual(status, 301)

        status, _ = dispatch_request("HEAD", "/", headers={"Host": "ekpal.in"})
        self.assertEqual(status, 200)
        status, _ = dispatch_request("HEAD", "/sitemap.xml", headers={"Host": "kinlypal.com"})
        self.assertEqual(status, 200)


if __name__ == "__main__":
    unittest.main()
