#!/usr/bin/env python3
"""Generate a read-only Basepedia upstream-watch report.

This script never edits cached data or broadcasts transactions.
"""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


WATCH_ROOT = Path(__file__).resolve().parent
SKILL_ROOT = WATCH_ROOT.parent / "basepedia"
REPOSITORY_ROOT = SKILL_ROOT.parent.parent

SOURCES = {
    "base_docs": "https://docs.base.org/llms.txt",
    "network_config": "https://docs.base.org/get-started/connect-to-base",
    "ecosystem_directory": "https://www.base.org/ecosystem",
    "defillama_chains": "https://api.llama.fi/v2/chains",
    "defillama_protocols": "https://api.llama.fi/protocols",
    "status": "https://status.base.org/",
    "announcements": "https://base.mirror.xyz/",
    "tokenized_stocks": "https://api.coinbase.com/v1/tokenized-stocks?page_size=500",
    "basescan_api": "https://api.basescan.org/",
    "blockscout_api": "https://base.blockscout.com/api",
    "agentkit": "https://github.com/coinbase/agentkit",
    "wallet_mcp": "https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/wallet-mcp",
    "x402": "https://docs.cdp.coinbase.com/x402/welcome",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def normalize_http_result(name: str, url: str, http_status: int | None, error: str | None) -> dict:
    if error:
        status = "blocked"
    elif http_status is not None and 200 <= http_status < 400:
        status = "ok"
    else:
        status = "blocked"
    return {
        "name": name,
        "url": url,
        "status": status,
        "http_status": http_status,
        "error": error,
    }


def fetch(name: str, url: str, timeout: int = 20) -> dict:
    request = Request(
        url,
        headers={"Accept": "*/*", "User-Agent": "Basepedia upstream watch"},
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            body = response.read()
            result = normalize_http_result(name, url, response.status, None)
            result["sha256"] = hashlib.sha256(body).hexdigest()
            result["bytes"] = len(body)
            return result
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        status = getattr(error, "code", None)
        return normalize_http_result(name, url, status, str(error))


def rpc_chain_check() -> dict:
    url = "https://mainnet.base.org"
    body = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": "eth_chainId", "params": []}
    ).encode("utf-8")
    request = Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": "Basepedia upstream watch"},
    )
    try:
        with urlopen(request, timeout=20) as response:
            payload = json.load(response)
        result_hex = payload.get("result")
        chain_id = int(result_hex, 16) if isinstance(result_hex, str) else None
        return {
            "name": "base_mainnet_rpc",
            "url": url,
            "status": "ok" if chain_id == 8453 else "review",
            "chain_id": chain_id,
            "expected_chain_id": 8453,
            "error": None if chain_id == 8453 else "RPC chain ID differs from cached network configuration",
        }
    except (json.JSONDecodeError, HTTPError, URLError, TimeoutError, OSError, ValueError) as error:
        return {
            "name": "base_mainnet_rpc",
            "url": url,
            "status": "blocked",
            "chain_id": None,
            "expected_chain_id": 8453,
            "error": str(error),
        }


def cache_dates() -> dict:
    dates = {}
    data_dir = SKILL_ROOT / "data"
    for path in sorted(data_dir.glob("*.json")):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
            dates[path.name] = {
                "updated_at": payload.get("updated_at"),
                "retrieved_at": payload.get("retrieved_at"),
            }
        except (OSError, json.JSONDecodeError) as error:
            dates[path.name] = {"updated_at": None, "retrieved_at": None, "error": str(error)}
    return dates


def render_markdown(report: dict) -> str:
    lines = [
        "# Basepedia upstream watch",
        "",
        f"- Retrieved: `{report['retrieved_at']}`",
        "- Mode: read-only",
        "- Contract addresses and chain parameters: human review only",
        "",
        "## Source results",
        "",
        "| Source | Status | HTTP | Error / review |",
        "|---|---|---:|---|",
    ]
    for result in report["source_results"]:
        error = result.get("error") or ""
        lines.append(
            f"| [{result['name']}]({result['url']}) | {result['status']} | "
            f"{result.get('http_status') or ''} | {error.replace('|', '\\|')} |"
        )
    lines.extend(
        [
            "",
            "## Human review",
            "",
        ]
    )
    review = [
        result for result in report["source_results"]
        if result["status"] in {"blocked", "review"}
    ]
    if not review:
        lines.append("No blocked or review-classified sources in this run.")
    else:
        for result in review:
            lines.append(
                f"- `{result['name']}`: {result['status']}."
                f" Preserve the last cached snapshot and investigate before editing."
            )
    lines.extend(
        [
            "",
            "## Cached snapshot dates",
            "",
        ]
    )
    for filename, dates in report["cached_dates"].items():
        lines.append(
            f"- `{filename}`: updated `{dates.get('updated_at')}`, "
            f"retrieved `{dates.get('retrieved_at')}`"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="write machine-readable report")
    parser.add_argument("--markdown", type=Path, help="write reviewable Markdown report")
    args = parser.parse_args()

    retrieved_at = utc_now()
    source_results = [fetch(name, url) for name, url in SOURCES.items()]
    source_results.append(rpc_chain_check())
    report = {
        "retrieved_at": retrieved_at,
        "mode": "read_only",
        "source_results": source_results,
        "cached_dates": cache_dates(),
        "safety": {
            "contract_addresses_auto_updated": False,
            "chain_parameters_auto_updated": False,
            "private_keys_accepted": False,
        },
    }

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.markdown:
        args.markdown.parent.mkdir(parents=True, exist_ok=True)
        args.markdown.write_text(render_markdown(report), encoding="utf-8")

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
