#!/usr/bin/env python3
"""Small read-only live-data CLI with explicit snapshot metadata."""

import argparse
import json
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


SOURCES = {
    "docs": "https://docs.base.org/llms.txt",
    "ecosystem": "https://www.base.org/ecosystem",
    "defillama_protocols": "https://api.llama.fi/protocols",
    "defillama_chains": "https://api.llama.fi/v2/chains",
    "status": "https://status.base.org/",
    "tokenized_stocks": "https://api.coinbase.com/v1/tokenized-stocks?page_size=500",
    "base_mainnet_rpc": "https://mainnet.base.org",
    "base_sepolia_rpc": "https://sepolia.base.org",
    "basescan_api": "https://api.basescan.org/",
    "blockscout_api": "https://base.blockscout.com/api",
}


def fetch_text(url: str, timeout: int = 20) -> tuple[str | None, str | None]:
    request = Request(url, headers={"Accept": "*/*", "User-Agent": "Basepedia live-data check"})
    try:
        with urlopen(request, timeout=timeout) as response:
            return response.read().decode("utf-8", errors="replace"), None
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        return None, str(error)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=sorted(SOURCES))
    args = parser.parse_args()
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    body, error = fetch_text(SOURCES[args.source])
    result = {
        "source": args.source,
        "primary_url": SOURCES[args.source],
        "retrieved_at": retrieved_at,
        "authentication": "none",
        "authority": "authoritative_or_primary" if args.source in {"docs", "ecosystem", "status", "tokenized_stocks"} else "third_party_derived",
        "status": "blocked" if error else "ok",
        "error": error,
        "body_sha256": None,
        "body_preview": None,
    }
    if body is not None:
        import hashlib

        result["body_sha256"] = hashlib.sha256(body.encode("utf-8")).hexdigest()
        result["body_preview"] = body[:500]
    print(json.dumps(result, indent=2))
    return 0 if not error else 1


if __name__ == "__main__":
    raise SystemExit(main())
