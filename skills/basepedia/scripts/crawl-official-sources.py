#!/usr/bin/env python3
"""Read official source indexes and emit a bounded crawl snapshot."""

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


SKILL_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = SKILL_ROOT / "data" / "official-sources.json"
LINK_PATTERN = re.compile(r"- \[([^\]]+)\]\((https://[^)]+)\)")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def fetch(url: str, timeout: int = 30) -> dict:
    request = Request(
        url,
        headers={"Accept": "text/markdown,text/plain,*/*", "User-Agent": "Basepedia official crawler"},
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            body = response.read()
            text = body.decode("utf-8", errors="replace")
            return {
                "url": url,
                "status": "ok",
                "http_status": response.status,
                "bytes": len(body),
                "sha256": hashlib.sha256(body).hexdigest(),
                "text_preview": text[:500],
                "error": None,
            }
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        http_status = getattr(error, "code", None)
        return {
            "url": url,
            "status": "blocked",
            "http_status": http_status,
            "bytes": None,
            "sha256": None,
            "text_preview": None,
            "error": str(error),
        }


def extract_index_links(url: str, text: str) -> list:
    records = []
    for title, link in LINK_PATTERN.findall(text):
        if link.startswith("https://docs.base.org/"):
            records.append({"title": title, "url": link})
        elif link.startswith("https://docs.cdp.coinbase.com/"):
            records.append({"title": title, "url": link})
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="write the crawl snapshot")
    parser.add_argument("--limit", type=int, default=40, help="maximum linked pages to crawl")
    args = parser.parse_args()

    retrieved_at = utc_now()
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    source_results = []
    linked_pages = []

    for source in registry["sources"]:
        if source["status"] not in {"reachable", "blocked_or_not_public", "not_found_404"}:
            continue
        if source["category"] in {"github_contracts", "github_deployment_records", "github_examples", "github"}:
            continue
        result = fetch(source["source_url"])
        source_results.append(
            {
                "id": source["id"],
                **result,
            }
        )
        if result["status"] == "ok" and "llms.txt" in source["source_url"]:
            fetched = fetch(source["source_url"])
            text_request = Request(
                source["source_url"],
                headers={"Accept": "text/plain", "User-Agent": "Basepedia official crawler"},
            )
            try:
                with urlopen(text_request, timeout=30) as response:
                    text = response.read().decode("utf-8", errors="replace")
                linked_pages.extend(extract_index_links(source["source_url"], text))
            except (HTTPError, URLError, TimeoutError, OSError):
                pass

    unique_pages = {}
    for page in linked_pages:
        unique_pages.setdefault(page["url"], page)
    crawl_pages = []
    for page in list(unique_pages.values())[: args.limit]:
        crawl_pages.append({**page, **fetch(page["url"])})

    snapshot = {
        "retrieved_at": retrieved_at,
        "mode": "official_sources_read_only",
        "source_results": source_results,
        "linked_pages": crawl_pages,
        "blocked_or_missing": [
            result["id"]
            for result in source_results
            if result["status"] != "ok"
        ],
        "safety": {
            "contract_addresses_auto_updated": False,
            "chain_parameters_auto_updated": False,
            "private_keys_accepted": False,
        },
    }

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(snapshot, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
