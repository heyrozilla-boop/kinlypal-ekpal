#!/usr/bin/env python3
"""Submit new and changed EkPal / KinlyPal URLs to IndexNow."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import seo_pages  # noqa: E402

INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
HOSTS = ("ekpal.in", "kinlypal.com")


def submit(host: str, urls: list[str], dry_run: bool = False) -> dict:
    payload = {
        "host": host,
        "key": seo_pages.INDEXNOW_KEY,
        "keyLocation": f"https://{host}/{seo_pages.INDEXNOW_KEY}.txt",
        "urlList": urls,
    }
    if dry_run:
        return {"host": host, "dryRun": True, "urlCount": len(urls), "payload": payload}
    request = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read().decode("utf-8", "replace")
            return {"host": host, "status": response.status, "body": body, "urlCount": len(urls)}
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace") if exc.fp else ""
        return {"host": host, "status": exc.code, "body": body, "urlCount": len(urls)}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=HOSTS, help="Submit one brand only")
    parser.add_argument("--url", action="append", default=[], help="Submit specific URL(s) instead of the sitemap")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    hosts = (args.host,) if args.host else HOSTS
    results = []
    for host in hosts:
        urls = args.url or seo_pages.public_urls(host)
        urls = [url for url in urls if url.startswith(f"https://{host}/") or url == f"https://{host}"]
        results.append(submit(host, urls, dry_run=args.dry_run))

    print(json.dumps(results, indent=2, ensure_ascii=False))
    failed = [item for item in results if not item.get("dryRun") and item.get("status") not in {200, 202}]
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
