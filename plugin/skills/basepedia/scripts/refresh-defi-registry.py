#!/usr/bin/env python3
"""Read-only comparison of selected live protocol registries against curated snapshots."""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.error import URLError
from urllib.request import Request, urlopen


SKILL_ROOT = Path(__file__).resolve().parents[1]
DEFI_DIR = SKILL_ROOT / "data" / "defi"


def normalize_beefy_vault(vault, retrieved_at):
    if vault.get("chain") != "base" and vault.get("network") != "base":
        raise ValueError("Only Base vault records can be normalized")
    return {
        "id": vault.get("id"),
        "protocol_id": "beefy",
        "name": vault.get("name"),
        "category": "vault",
        "purpose": "Beefy yield vault; API status and strategy can change.",
        "chain_id": 8453,
        "network": "Base Mainnet",
        "address": vault.get("earnContractAddress"),
        "source_url": "https://api.beefy.finance/vaults",
        "source_repository": "https://github.com/beefyfinance",
        "explorer_url": (
            f"https://basescan.org/address/{vault.get('earnContractAddress')}"
            if vault.get("earnContractAddress")
            else None
        ),
        "abi_or_source_reference": None,
        "deployment_transaction": None,
        "verification_status": "unknown",
        "verification_evidence": None,
        "verification_checked_at": None,
        "strategy_address": vault.get("strategy"),
        "underlying_address": vault.get("tokenAddress"),
        "deployment_status": "deprecated" if vault.get("status") == "eol" else "active",
        "api_status": vault.get("status", "unknown"),
        "last_checked": retrieved_at,
        "bytecode_check_date": None,
        "bytecode_check_status": "not_checked",
        "proxy": None,
        "decimals": vault.get("tokenDecimals"),
        "address_kind": "third-party",
        "known_caveats": (
            "Third-party API observation. API listing is not source verification, audit evidence, "
            "or Base endorsement. Confirm vault and strategy bytecode, source, status, and risk "
            "before any integration."
        ),
    }


def compare_addresses(cached_records, live_records):
    cached = {record["id"]: record for record in cached_records}
    live = {record["id"]: record for record in live_records}
    return {
        "new": sorted(live.keys() - cached.keys()),
        "missing_from_live": sorted(cached.keys() - live.keys()),
        "changed": sorted(
            record_id
            for record_id in cached.keys() & live.keys()
            if (cached[record_id].get("address") or "").lower()
            != (live[record_id].get("address") or "").lower()
        ),
        "status_changed": sorted(
            record_id
            for record_id in cached.keys() & live.keys()
            if cached[record_id].get("api_status")
            != live[record_id].get("api_status")
        ),
        "strategy_changed": sorted(
            record_id
            for record_id in cached.keys() & live.keys()
            if (cached[record_id].get("strategy_address") or "").lower()
            != (live[record_id].get("strategy_address") or "").lower()
        ),
    }


def fingerprint_sources(sources, fetcher):
    results = []
    for source in sources:
        try:
            body = fetcher(source["source_url"])
            digest = hashlib.sha256(body).hexdigest()
            baseline = source.get("snapshot_sha256")
            results.append({
                "id": source["id"],
                "url": source["source_url"],
                "status": "unchanged" if baseline == digest else (
                    "baseline_missing" if not baseline else "changed"
                ),
                "sha256": digest,
                "baseline_sha256": baseline,
                "action": "none" if baseline == digest else "human_review",
            })
        except (OSError, HTTPError, URLError, TimeoutError, ValueError) as error:
            results.append({
                "id": source["id"],
                "url": source["source_url"],
                "status": "blocked",
                "sha256": None,
                "baseline_sha256": source.get("snapshot_sha256"),
                "error": str(error),
                "action": "retain_cached_data_and_report",
            })
    return results


def fetch_bytes(url):
    request = Request(url, headers={"User-Agent": "Basepedia-read-only-registry-check/1.0"})
    with urlopen(request, timeout=30) as response:
        return response.read()


def fetch_json(url):
    return json.loads(fetch_bytes(url).decode("utf-8"))


def load_cached_vault_snapshot(path):
    try:
        cached_data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return [], "not_bundled"
    return cached_data.get("vaults", []), "available"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-live",
        action="store_true",
        help="check configured public sources and the Beefy Base vault API; no credentials or writes",
    )
    args = parser.parse_args()
    if not args.check_live:
        parser.error("pass --check-live to perform the read-only public API comparison")

    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    try:
        sources = json.loads((DEFI_DIR / "sources.json").read_text(encoding="utf-8"))
        source_results = fingerprint_sources(sources.get("sources", []), fetch_bytes)
        payload = fetch_json("https://api.beefy.finance/vaults")
        if not isinstance(payload, list):
            raise ValueError("Beefy API response must be a JSON array")
        live = [
            normalize_beefy_vault(vault, timestamp)
            for vault in payload
            if isinstance(vault, dict) and (vault.get("chain") == "base" or vault.get("network") == "base")
        ]
    except (OSError, URLError, TimeoutError, ValueError, json.JSONDecodeError) as error:
        print(f"Beefy live source blocked or invalid: {error}", file=sys.stderr)
        return 2

    cached_path = DEFI_DIR / "vaults.json"
    try:
        cached_vaults, cached_snapshot_status = load_cached_vault_snapshot(cached_path)
    except (OSError, json.JSONDecodeError) as error:
        print(f"Could not read the cached vault snapshot: {error}", file=sys.stderr)
        return 1
    diff = compare_addresses(cached_vaults, live)
    print(json.dumps({
        "source": "https://api.beefy.finance/vaults",
        "source_class": "third_party_live_observation",
        "retrieved_at": timestamp,
        "live_base_vault_count": len(live),
        "cached_snapshot_status": cached_snapshot_status,
        "vault_changes_requiring_human_review": diff,
        "source_fingerprints": source_results,
        "blocked_sources": [
            result["id"] for result in source_results if result["status"] == "blocked"
        ],
        "changed_sources": [
            result["id"] for result in source_results
            if result["status"] in {"changed", "baseline_missing"}
        ],
        "note": (
            "Read-only report. API presence is not endorsement, audit evidence, or source verification. "
            + (
                "No cached vault snapshot is bundled; all live records are candidates without a baseline."
                if cached_snapshot_status == "not_bundled"
                else ""
            )
        ),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
