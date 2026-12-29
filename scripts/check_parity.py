#!/usr/bin/env python3
"""Fetch every public route for both brands and assert production parity."""

from __future__ import annotations

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLEDGE = "100% Strictly Non-Intimate · Non-Physical · Platonic Companionship"
LIVE_HOME_PHRASE = "Strictly Non-Intimate Human Companionship"
BUDDY_ROUTES = [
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
HOSTS = {
    "ekpal.in": {
        "brand": "EkPal",
        "email": "hello@ekpal.in",
        "other_email": "hello@kinlypal.com",
        "home_title": "E K P A L · Strictly Non-Intimate Human Companionship",
        "home_h1": "SIT TOGETHER. BE HEARD. NEVER FEEL ALONE.",
        "stories_title": "Stories & Community Feedback · EkPal",
        "stories_h1": "HUMAN STORIES ACROSS DELHI-NCR & THE WORLD",
        "hindi": True,
    },
    "kinlypal.com": {
        "brand": "KinlyPal",
        "email": "hello@kinlypal.com",
        "other_email": "hello@ekpal.in",
        "home_title": "K I N L Y P A L · Strictly Non-Intimate Human Companionship",
        "home_h1": "SIT TOGETHER. BE HEARD. NEVER FEEL ALONE.",
        "stories_title": "Stories & Community Feedback · KinlyPal",
        "stories_h1": "HUMAN STORIES ACROSS DELHI-NCR & THE WORLD",
        "hindi": False,
    },
}


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.h1s: list[str] = []
        self._in_h1 = False
        self._h1: list[str] = []
        self.canonical = ""
        self.description = ""
        self.jsonld: list[str] = []
        self._in_jsonld = False
        self._jsonld: list[str] = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self._in_h1 = True
            self._h1 = []
        elif tag == "link" and data.get("rel") == "canonical":
            self.canonical = data.get("href", "")
        elif tag == "meta" and data.get("name", "").lower() == "description":
            self.description = data.get("content", "")
        elif tag == "script" and data.get("type") == "application/ld+json":
            self._in_jsonld = True
            self._jsonld = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_h1 = False
            self.h1s.append("".join(self._h1).strip())
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append("".join(self._jsonld))

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_h1:
            self._h1.append(data)
        if self._in_jsonld:
            self._jsonld.append(data)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def fetch(base: str, path: str, host: str, method: str = "GET", body: bytes | None = None):
    req = urllib.request.Request(
        base.rstrip("/") + path,
        data=body,
        method=method,
        headers={
            "Host": host,
            "User-Agent": "kinlypal-parity-check/1.0",
            **({"Content-Type": "application/json"} if body else {}),
        },
    )
    try:
        with _OPENER.open(req, timeout=20) as resp:
            return resp.status, dict(resp.headers), resp.read(), resp.geturl()
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers or {}), exc.read() if exc.fp else b"", path


def parse_html(raw: bytes) -> PageParser:
    parser = PageParser()
    parser.feed(raw.decode("utf-8", "replace"))
    return parser


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def check_html_page(errors, host, spec, path, raw, expect_title, expect_h1, expect_canonical):
    page = parse_html(raw)
    html = raw.decode("utf-8", "replace")
    if page.title.strip() != expect_title:
        fail(errors, f"{host}{path} title {page.title!r} != {expect_title!r}")
    if expect_h1 not in page.h1s:
        fail(errors, f"{host}{path} H1 {page.h1s!r} missing {expect_h1!r}")
    if page.canonical != expect_canonical:
        fail(errors, f"{host}{path} canonical {page.canonical!r} != {expect_canonical!r}")
    if not page.description:
        fail(errors, f"{host}{path} missing meta description")
    if not page.jsonld:
        fail(errors, f"{host}{path} missing JSON-LD")
    if spec["email"] not in html:
        fail(errors, f"{host}{path} missing {spec['email']}")
    if spec["other_email"] in html:
        fail(errors, f"{host}{path} leaked {spec['other_email']}")
    if "non-intimate" not in html.lower() and "Non-Intimate" not in html:
        fail(errors, f"{host}{path} missing non-intimate wording")
    if not spec["hindi"] and re.search(r"[\u0900-\u097F]", html):
        fail(errors, f"{host}{path} contains Hindi on English-only KinlyPal")
    if "Real Human Companionship" in html:
        fail(errors, f"{host}{path} still uses the old Pages title")
    return page


def run_checks(base: str) -> list[str]:
    errors: list[str] = []
    seo = json.loads((ROOT / "seo-content.json").read_text(encoding="utf-8"))
    pages_by_path = {page["path"]: page for page in seo["pages"]}

    for host, spec in HOSTS.items():
        origin = f"https://{host}"

        status, _, raw, _ = fetch(base, "/", host)
        if status != 200:
            fail(errors, f"{host}/ status {status}")
        else:
            check_html_page(
                errors, host, spec, "/", raw, spec["home_title"], spec["home_h1"], f"{origin}/"
            )
            html = raw.decode("utf-8", "replace")
            if LIVE_HOME_PHRASE not in html:
                fail(errors, f"{host}/ missing live homepage phrase")
            if "100% PLATONIC &amp; NON-INTIMATE" not in html and "100% PLATONIC & NON-INTIMATE" not in html:
                fail(errors, f"{host}/ missing live platonic fox-bar wording")
            if "CHARDHAM" not in html:
                fail(errors, f"{host}/ missing live Chardham copy")
            if "+91 92175 45701" not in html:
                fail(errors, f"{host}/ missing WhatsApp number")
            if "booking-form" not in html:
                fail(errors, f"{host}/ missing booking form")

        for path in ("/stories.html", "/stories"):
            status, _, raw, _ = fetch(base, path, host)
            if status != 200:
                fail(errors, f"{host}{path} status {status}")
                continue
            check_html_page(
                errors,
                host,
                spec,
                path,
                raw,
                spec["stories_title"],
                spec["stories_h1"],
                f"{origin}/stories.html",
            )

        for path, title in (
            ("/cards.html", "Executive Visiting Cards — EkPal.in & KinlyPal.com"),
            ("/admin", "Admin Dashboard — EkPal.in & KinlyPal.com"),
        ):
            status, _, raw, _ = fetch(base, path, host)
            if status != 200:
                fail(errors, f"{host}{path} status {status}")
                continue
            page = parse_html(raw)
            if page.title.strip() != title:
                fail(errors, f"{host}{path} title {page.title!r}")
            if page.canonical != f"{origin}{path if path != '/admin' else '/admin'}":
                fail(errors, f"{host}{path} canonical {page.canonical!r}")

        titles = {}
        for route in BUDDY_ROUTES:
            status, _, raw, _ = fetch(base, route, host)
            if status != 200:
                fail(errors, f"{host}{route} status {status}")
                continue
            pack = pages_by_path[route]["ekpal" if spec["hindi"] else "kinlypal"]["en"]
            page = check_html_page(
                errors, host, spec, route, raw, pack["title"], pack["h1"], f"{origin}{route}"
            )
            html = raw.decode("utf-8", "replace")
            if PLEDGE not in html:
                fail(errors, f"{host}{route} missing pledge")
            if spec["brand"] not in html:
                fail(errors, f"{host}{route} missing brand {spec['brand']}")
            titles[route] = page.title.strip()
            if spec["hindi"]:
                hi_status, _, hi_raw, _ = fetch(base, route + "?lang=hi", host)
                if hi_status != 200:
                    fail(errors, f"{host}{route}?lang=hi status {hi_status}")
                else:
                    hi_pack = pages_by_path[route]["ekpal"]["hi"]
                    check_html_page(
                        errors,
                        host,
                        spec,
                        route + "?lang=hi",
                        hi_raw,
                        hi_pack["title"],
                        hi_pack["h1"],
                        f"{origin}{route}?lang=hi",
                    )
        if titles.get("/coffee-buddy") == spec["home_title"]:
            fail(errors, f"{host}/coffee-buddy reused the homepage title")
        if len(set(titles.values())) != len(titles):
            fail(errors, f"{host} buddy routes do not all have unique titles")

        status, headers, _, _ = fetch(base, "/vacation-buddy", host)
        location = headers.get("Location") or headers.get("location") or ""
        if status != 301 or "/tour-and-vacation-buddy" not in location:
            fail(errors, f"{host}/vacation-buddy expected 301 to /tour-and-vacation-buddy, got {status} {location}")

        status, _, raw, _ = fetch(base, "/robots.txt", host)
        robots = raw.decode("utf-8", "replace")
        if status != 200 or f"Sitemap: {origin}/sitemap.xml" not in robots:
            fail(errors, f"{host}/robots.txt unexpected: {status} {robots[:120]!r}")
        if "Disallow: /admin" not in robots:
            fail(errors, f"{host}/robots.txt missing admin disallow")

        status, _, raw, _ = fetch(base, "/sitemap.xml", host)
        sitemap = raw.decode("utf-8", "replace")
        if status != 200 or f"{origin}/coffee-buddy" not in sitemap or f"{origin}/stories.html" not in sitemap:
            fail(errors, f"{host}/sitemap.xml missing branded URLs")
        if f"{origin}/blog" not in sitemap:
            fail(errors, f"{host}/sitemap.xml missing blog")
        if spec["hindi"] and f"{origin}/coffee-buddy?lang=hi" not in sitemap:
            fail(errors, f"{host}/sitemap.xml missing Hindi URLs")

        status, headers, _, _ = fetch(base, "/", "www." + host)
        location = headers.get("Location") or headers.get("location") or ""
        if status != 301 or location != f"{origin}/":
            fail(errors, f"www.{host}/ expected 301 to {origin}/, got {status} {location}")

        status, _, raw, _ = fetch(base, "/fab074c290f50798a742824f8d1f93ab.txt", host)
        if status != 200 or b"fab074c290f50798a742824f8d1f93ab" not in raw:
            fail(errors, f"{host} IndexNow key file missing")

        status, _, raw, _ = fetch(base, "/llms.txt", host)
        llms = raw.decode("utf-8", "replace")
        if status != 200 or PLEDGE not in llms or spec["email"] not in llms:
            fail(errors, f"{host}/llms.txt missing pledge or email")

        status, _, raw, _ = fetch(base, "/api/health", host)
        if status != 200 or b'"ok": true' not in raw.replace(b" ", b""):
            # tolerate pretty or compact JSON
            try:
                payload = json.loads(raw.decode())
            except Exception:
                payload = {}
            if status != 200 or not payload.get("ok"):
                fail(errors, f"{host}/api/health failed: {status} {raw[:80]!r}")

        booking = json.dumps(
            {
                "brand": host,
                "fullName": "Parity Check",
                "contact": "+919800000099",
                "email": "parity@example.com",
                "cityCountry": "Noida" if spec["hindi"] else "London",
                "ageGroup": "adult",
                "serviceMode": "intro-call",
                "planId": "intro-call",
                "preferredLanguage": "English",
                "notes": "parity",
            }
        ).encode()
        status, _, raw, _ = fetch(base, "/api/bookings", host, method="POST", body=booking)
        if status != 201:
            fail(errors, f"{host}/api/bookings status {status} {raw[:120]!r}")

        status, _, raw, _ = fetch(base, "/images/slide-1.jpg", host)
        if status != 200 or len(raw) < 1000:
            fail(errors, f"{host}/images/slide-1.jpg missing")

    return errors


def wait_for_server(base: str, timeout: float = 15.0) -> None:
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        try:
            status, _, _, _ = fetch(base, "/api/health", "ekpal.in")
            if status == 200:
                return
        except Exception as exc:
            last = exc
        time.sleep(0.15)
    raise RuntimeError(f"server did not become ready at {base}: {last}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="", help="Already running server, e.g. http://127.0.0.1:8000")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()

    proc = None
    base = args.base
    try:
        if not base:
            env = os.environ.copy()
            env["HOST"] = "127.0.0.1"
            env["PORT"] = str(args.port)
            proc = subprocess.Popen(
                [sys.executable, str(ROOT / "server.py")],
                cwd=str(ROOT),
                env=env,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
            )
            base = f"http://127.0.0.1:{args.port}"
            wait_for_server(base)
        errors = run_checks(base)
    finally:
        if proc is not None:
            proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()

    if errors:
        print(f"FAILED {len(errors)} checks")
        for item in errors:
            print(" -", item)
        return 1
    print("PASS parity checks for ekpal.in and kinlypal.com")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
