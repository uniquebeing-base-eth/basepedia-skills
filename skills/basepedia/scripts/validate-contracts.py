#!/usr/bin/env python3
"""Validate contract data locally, with an optional Base RPC presence check."""

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


SKILL_ROOT = Path(__file__).resolve().parents[1]
ADDRESS_PATTERN = re.compile(r"^0x[0-9a-fA-F]{40}$")
BASE_RPC = "https://mainnet.base.org"


def rpc_call(method: str, params: list):
    body = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    ).encode("utf-8")
    request = Request(
        BASE_RPC,
        data=body,
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=15) as response:
        payload = json.load(response)
    if "error" in payload:
        raise RuntimeError(f"{method} returned RPC error: {payload['error']}")
    if "result" not in payload:
        raise RuntimeError(f"{method} response did not contain a result")
    return payload["result"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-rpc",
        action="store_true",
        help="confirm Base Mainnet chain ID and non-empty bytecode for data/tokens.json records",
    )
    args = parser.parse_args()

    errors = []
    rpc_contracts = []
    address_count = 0
    seen_addresses = {}
    ticker_symbols = {}

    for filename in ("contracts.json", "tokens.json", "tokenized-stocks.json"):
        path = SKILL_ROOT / "data" / filename
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{filename}: {error}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{filename}: top-level JSON value must be an object")
            continue
        if filename == "contracts.json":
            records = data.get("contracts")
        else:
            if data.get("chain_id") != 8453:
                errors.append(f"{filename}: chain_id must be 8453")
            records = data.get("tokens")
        if not isinstance(records, list):
            collection = "contracts" if filename == "contracts.json" else "tokens"
            errors.append(f"{filename}: '{collection}' must be an array")
            continue
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                errors.append(f"{filename}: record {index} must be an object")
                continue
            label = record.get("name") or record.get("symbol") or record.get("token_symbol") or f"record {index}"
            address = record.get("address")
            if not isinstance(address, str) or not ADDRESS_PATTERN.fullmatch(address):
                errors.append(f"{filename} ({label}): invalid EVM address {address!r}")
                continue
            normalized_address = address.lower()
            record_chain_id = record.get("chain_id", 8453)
            duplicate_key = (filename, record_chain_id, normalized_address)
            previous = seen_addresses.get(duplicate_key)
            if previous:
                errors.append(f"{filename} ({label}): duplicate address {address} also used by {previous}")
            else:
                seen_addresses[duplicate_key] = f"{filename}:{label}"
            address_count += 1
            if filename == "contracts.json":
                required = (
                    "network",
                    "chain_id",
                    "name",
                    "role",
                    "address",
                    "source_url",
                    "bytecode_check_date",
                    "source_code_verification_status",
                    "proxy_or_implementation",
                    "decimals",
                    "last_reviewed",
                    "known_caveats",
                    "address_kind",
                )
                for field in required:
                    if field not in record:
                        errors.append(f"{filename} ({label}): missing required field {field}")
                chain_id = record.get("chain_id")
                if chain_id not in {8453, 84532}:
                    errors.append(f"{filename} ({label}): unsupported Base chain_id {chain_id!r}")
                if record.get("address_kind") not in {"canonical", "third-party"}:
                    errors.append(f"{filename} ({label}): address_kind must be canonical or third-party")
                if record.get("source_code_verification_status") not in {
                    "not_independently_checked",
                    "verified",
                    "unverified",
                    "unknown",
                }:
                    errors.append(f"{filename} ({label}): invalid source verification status")
                if record.get("chain_id") == 8453:
                    rpc_contracts.append((filename, label, address))
            elif filename == "tokens.json":
                decimals = record.get("decimals")
                if not isinstance(decimals, int) or not 0 <= decimals <= 255:
                    errors.append(f"{filename} ({label}): decimals must be an integer from 0 to 255")
                if not record.get("sources"):
                    errors.append(f"{filename} ({label}): missing authoritative source")
                symbol = record.get("symbol")
                if isinstance(symbol, str):
                    previous = ticker_symbols.get(symbol.upper())
                    if previous:
                        errors.append(f"{filename} ({label}): ticker collision for {symbol} with {previous}")
                    else:
                        ticker_symbols[symbol.upper()] = f"{filename}:{label}"
                rpc_contracts.append((filename, label, address))
            else:
                decimals = record.get("decimals")
                if not isinstance(decimals, int) or not 0 <= decimals <= 255:
                    errors.append(f"{filename} ({label}): decimals must be an integer from 0 to 255")
                if record.get("source_code_verification_status") != "not_asserted_by_api":
                    errors.append(f"{filename} ({label}): API listing must not assert source-code verification")

    if args.check_rpc and not errors:
        try:
            chain_id = int(rpc_call("eth_chainId", []), 16)
            if chain_id != 8453:
                errors.append(f"RPC returned chain ID {chain_id}, expected 8453")
            else:
                for filename, label, address in rpc_contracts:
                    bytecode = rpc_call("eth_getCode", [address, "latest"])
                    if not isinstance(bytecode, str) or bytecode in {"0x", "0x0"}:
                        errors.append(f"{filename} ({label}): no bytecode at {address} on Base")
        except (OSError, URLError, TimeoutError, ValueError, RuntimeError) as error:
            errors.append(f"Base RPC check failed: {error}")

    if errors:
        print("Contract validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Contract records valid locally ({address_count} addresses).")
    if args.check_rpc:
        print(f"Base RPC chain ID and bytecode checks passed for {len(rpc_contracts)} curated token records.")
        print("Coinbase API stock records were not checked on-chain.")
    else:
        print("On-chain presence and source-code verification were not checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
