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

    lines = [f"{method} {path} HTTP/1.1", "Host: 127.0.0.1:8000"]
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


if __name__ == "__main__":
    unittest.main()
