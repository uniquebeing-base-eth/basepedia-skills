#!/usr/bin/env python3
"""Validate the network-scoped Base DeFi contract registry."""

import json
import re
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen
from urllib.parse import urlsplit


SKILL_ROOT = Path(__file__).resolve().parents[1]
ADDRESS_PATTERN = re.compile(r"^0x[0-9a-fA-F]{40}$")
NETWORKS = {8453: "Base Mainnet", 84532: "Base Sepolia"}
RPC_URLS = {8453: "https://mainnet.base.org", 84532: "https://sepolia.base.org"}
REQUIRED_CONTRACT_FIELDS = {
    "id",
    "protocol_id",
    "network",
    "chain_id",
    "name",
    "category",
    "purpose",
    "address",
    "source_url",
    "source_repository",
    "explorer_url",
    "abi_or_source_reference",
    "deployment_transaction",
    "verification_status",
    "deployment_status",
    "last_checked",
    "bytecode_check_date",
    "bytecode_check_status",
    "proxy",
    "decimals",
    "address_kind",
    "known_caveats",
}


def is_https_url(value):
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
    except ValueError:
        return False
    return parsed.scheme == "https" and bool(parsed.netloc)


def validate_registry(protocol_data, contract_data):
    errors = []
    protocols = protocol_data.get("protocols")
    contracts = contract_data.get("contracts")
    if not isinstance(protocols, list):
        return ["protocols must be an array"]
    if not isinstance(contracts, list):
        return ["contracts must be an array"]

    protocol_ids = set()
    for index, protocol in enumerate(protocols):
        label = protocol.get("id", f"protocol {index}")
        if label in protocol_ids:
            errors.append(f"duplicate protocol id {label}")
        protocol_ids.add(label)
        for field in ("name", "category", "source_url", "repository", "networks", "discovery"):
            if field not in protocol:
                errors.append(f"{label}: missing required protocol field {field}")
        for field in ("source_url", "repository"):
            if field in protocol and not is_https_url(protocol[field]):
                errors.append(f"{label}: {field} must be HTTPS")
        for chain_id in ("8453", "84532"):
            network = protocol.get("networks", {}).get(chain_id)
            if not isinstance(network, dict) or network.get("status") not in {
                "curated",
                "dynamic_discovery_only",
                "not_yet_curated",
                "not_listed_by_checked_source",
            }:
                errors.append(f"{label}: missing valid network status for chain {chain_id}")

    contract_ids = set()
    chain_addresses = set()
    for index, contract in enumerate(contracts):
        label = contract.get("id", f"contract {index}")
        missing = REQUIRED_CONTRACT_FIELDS - contract.keys()
        for field in sorted(missing):
            errors.append(f"{label}: missing required field {field}")
        if label in contract_ids:
            errors.append(f"duplicate contract id {label}")
        contract_ids.add(label)
        protocol_id = contract.get("protocol_id")
        if protocol_id not in protocol_ids:
            errors.append(f"{label}: unknown protocol_id {protocol_id!r}")

        chain_id = contract.get("chain_id")
        if chain_id not in NETWORKS:
            errors.append(f"{label}: unsupported chain_id {chain_id!r}")
        elif contract.get("network") != NETWORKS[chain_id]:
            errors.append(f"{label}: network does not match chain_id {chain_id}")

        address = contract.get("address")
        if not isinstance(address, str) or not ADDRESS_PATTERN.fullmatch(address):
            errors.append(f"{label}: invalid EVM address {address!r}")
        elif chain_id in NETWORKS:
            duplicate_key = (chain_id, address.lower())
            if duplicate_key in chain_addresses:
                errors.append(f"{label}: duplicate chain/address {chain_id}/{address}")
            chain_addresses.add(duplicate_key)

        for field in ("source_url", "source_repository", "explorer_url"):
            if field in contract and not is_https_url(contract[field]):
                errors.append(f"{label}: {field} must be HTTPS")
        if contract.get("verification_status") not in {
            "unknown",
            "unverified",
            "verified",
            "not_applicable",
        }:
            errors.append(f"{label}: invalid source-code verification status")
        if contract.get("verification_status") == "verified":
            evidence = contract.get("verification_evidence")
            checked_at = str(contract.get("verification_checked_at", ""))
            if not is_https_url(evidence) or not re.fullmatch(
                r"\d{4}-\d{2}-\d{2}T.*Z", checked_at
            ):
                errors.append(f"{label}: verified status requires dated verification evidence")
        if contract.get("deployment_status") not in {
            "active",
            "deprecated",
            "replaced",
            "unknown",
        }:
            errors.append(f"{label}: invalid deployment status")
        if contract.get("bytecode_check_status") not in {
            "present",
            "missing",
            "not_checked",
            "failed",
        }:
            errors.append(f"{label}: invalid bytecode check status")
        if contract.get("bytecode_check_status") == "present" and not contract.get(
            "bytecode_check_date"
        ):
            errors.append(f"{label}: present bytecode requires a check date")
        proxy = contract.get("proxy")
        if proxy is not None:
            if not isinstance(proxy, dict):
                errors.append(f"{label}: proxy must be null or an object")
            else:
                implementation = proxy.get("implementation_address")
                if not isinstance(implementation, str) or not ADDRESS_PATTERN.fullmatch(
                    implementation
                ):
                    errors.append(f"{label}: proxy implementation_address must be an EVM address")
                elif isinstance(address, str) and implementation.lower() == address.lower():
                    errors.append(f"{label}: proxy cannot implement itself")
        decimals = contract.get("decimals")
        if decimals is not None and (
            not isinstance(decimals, int) or not 0 <= decimals <= 255
        ):
            errors.append(f"{label}: decimals must be null or an integer from 0 to 255")
        if contract.get("address_kind") not in {"canonical", "third-party", "community"}:
            errors.append(f"{label}: invalid address_kind")
    return errors


def validate_source_registry(source_data, protocol_ids):
    errors = []
    sources = source_data.get("sources")
    if not isinstance(sources, list):
        return ["sources must be an array"]
    source_ids = set()
    required = {
        "id",
        "protocol_id",
        "source_url",
        "source_type",
        "authentication",
        "rate_limits",
        "pagination",
        "failure_behavior",
        "recommended_cache_interval",
        "snapshot_date",
        "retrieved_at",
        "evidence_class",
        "snapshot_sha256",
        "retrieval_status",
    }
    for index, source in enumerate(sources):
        label = source.get("id", f"source {index}")
        for field in sorted(required - source.keys()):
            errors.append(f"{label}: missing required source field {field}")
        if label in source_ids:
            errors.append(f"duplicate source id {label}")
        source_ids.add(label)
        if source.get("protocol_id") not in protocol_ids:
            errors.append(f"{label}: unknown protocol_id {source.get('protocol_id')!r}")
        if not is_https_url(source.get("source_url")):
            errors.append(f"{label}: source_url must be HTTPS")
        if source.get("evidence_class") not in {
            "official_source",
            "third_party_live_observation",
        }:
            errors.append(f"{label}: invalid evidence_class")
        if source.get("retrieval_status") not in {"ok", "blocked"}:
            errors.append(f"{label}: invalid retrieval_status")
        digest = source.get("snapshot_sha256")
        if source.get("retrieval_status") == "ok" and not re.fullmatch(
            r"[0-9a-f]{64}", str(digest)
        ):
            errors.append(f"{label}: successful retrieval requires a SHA-256 snapshot")
        if source.get("retrieval_status") == "blocked" and not source.get(
            "retrieval_error"
        ):
            errors.append(f"{label}: blocked source requires an explicit retrieval_error")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(source.get("snapshot_date", ""))):
            errors.append(f"{label}: invalid snapshot_date")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T.*Z", str(source.get("retrieved_at", ""))):
            errors.append(f"{label}: retrieved_at must be a UTC timestamp")
    return errors


def validate_vault_snapshot(vault_data):
    errors = []
    vaults = vault_data.get("vaults")
    if not isinstance(vaults, list):
        return ["vaults must be an array"]
    if not vault_data.get("retrieved_at"):
        errors.append("vault snapshot is missing retrieved_at")
    ids = set()
    for index, vault in enumerate(vaults):
        label = vault.get("id", f"vault {index}")
        for field in sorted(REQUIRED_CONTRACT_FIELDS - vault.keys()):
            errors.append(f"{label}: missing required vault field {field}")
        if label in ids:
            errors.append(f"duplicate vault id {label}")
        ids.add(label)
        if (
            vault.get("protocol_id") != "beefy"
            or vault.get("chain_id") != 8453
            or vault.get("network") != "Base Mainnet"
        ):
            errors.append(f"{label}: expected Beefy Base Mainnet record")
        if not isinstance(vault.get("address"), str) or not ADDRESS_PATTERN.fullmatch(
            vault.get("address", "")
        ):
            errors.append(f"{label}: invalid vault address")
        if not is_https_url(vault.get("source_url")):
            errors.append(f"{label}: source_url must be HTTPS")
        if vault.get("verification_status") != "unknown":
            errors.append(f"{label}: API data must not assert source verification")
        if vault.get("deployment_status") not in {"active", "deprecated", "replaced", "unknown"}:
            errors.append(f"{label}: invalid deployment status")
        if vault.get("api_status") not in {"active", "eol", "paused", "unknown"}:
            errors.append(f"{label}: invalid Beefy API status")
    return errors


def validate_discovery_registry(discovery_data, protocol_ids):
    errors = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(discovery_data.get("updated_at", ""))):
        errors.append("discovery registry has invalid updated_at")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T.*Z", str(discovery_data.get("retrieved_at", ""))):
        errors.append("discovery registry retrieved_at must be a UTC timestamp")
    mechanisms = discovery_data.get("mechanisms")
    if not isinstance(mechanisms, list):
        return ["mechanisms must be an array"]
    mechanism_ids = set()
    discovered_protocols = set()
    required = {
        "id",
        "protocol_id",
        "chain_ids",
        "mechanism",
        "source_url",
        "authentication",
        "rate_limits",
        "pagination",
        "failure_behavior",
        "recommended_cache_interval",
        "evidence_class",
        "review_required",
    }
    for index, mechanism in enumerate(mechanisms):
        label = mechanism.get("id", f"mechanism {index}")
        for field in sorted(required - mechanism.keys()):
            errors.append(f"{label}: missing required discovery field {field}")
        if label in mechanism_ids:
            errors.append(f"duplicate discovery id {label}")
        mechanism_ids.add(label)
        if mechanism.get("protocol_id") not in protocol_ids:
            errors.append(f"{label}: unknown protocol_id {mechanism.get('protocol_id')!r}")
        else:
            discovered_protocols.add(mechanism["protocol_id"])
        if not is_https_url(mechanism.get("source_url")):
            errors.append(f"{label}: source_url must be HTTPS")
        if not isinstance(mechanism.get("chain_ids"), list) or not mechanism.get(
            "chain_ids"
        ):
            errors.append(f"{label}: chain_ids must be a non-empty array")
        elif any(chain_id not in NETWORKS for chain_id in mechanism["chain_ids"]):
            errors.append(f"{label}: chain_ids may only include Base Mainnet/Sepolia")
        elif len(set(mechanism["chain_ids"])) != len(mechanism["chain_ids"]):
            errors.append(f"{label}: chain_ids must not contain duplicates")
        for field in (
            "mechanism",
            "authentication",
            "rate_limits",
            "pagination",
            "failure_behavior",
            "recommended_cache_interval",
        ):
            if not isinstance(mechanism.get(field), str) or not mechanism[field].strip():
                errors.append(f"{label}: {field} must be a non-empty string")
        if mechanism.get("evidence_class") not in {
            "official_source",
            "third_party_live_observation",
        }:
            errors.append(f"{label}: invalid evidence_class")
        if mechanism.get("review_required") is not True:
            errors.append(f"{label}: discovery changes must require review")
    for protocol_id in sorted(protocol_ids - discovered_protocols):
        errors.append(f"{protocol_id}: missing dynamic/static discovery guidance")
    return errors


def rpc_call(url, method, params):
    body = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    ).encode("utf-8")
    request = Request(url, data=body, headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=20) as response:
        payload = json.load(response)
    if "error" in payload:
        raise RuntimeError(f"{method} returned RPC error: {payload['error']}")
    if "result" not in payload:
        raise RuntimeError(f"{method} response did not contain result")
    return payload["result"]


def load_optional_vault_snapshot(path):
    try:
        return json.loads(path.read_text(encoding="utf-8")), True
    except FileNotFoundError:
        return None, False


def check_rpc_presence(contracts):
    errors = []
    counts = {}
    by_chain = {}
    for record in contracts:
        by_chain.setdefault(record["chain_id"], []).append(record)
    for chain_id, records in by_chain.items():
        try:
            actual_chain_id = int(rpc_call(RPC_URLS[chain_id], "eth_chainId", []), 16)
            if actual_chain_id != chain_id:
                errors.append(
                    f"{NETWORKS[chain_id]} RPC returned chain ID {actual_chain_id}"
                )
                continue
            for record in records:
                code = rpc_call(
                    RPC_URLS[chain_id], "eth_getCode", [record["address"], "latest"]
                )
                if not isinstance(code, str) or code in {"0x", "0x0"}:
                    errors.append(
                        f"{record['id']}: no bytecode at {record['address']} on chain {chain_id}"
                    )
                proxy = record.get("proxy")
                implementation = (
                    proxy.get("implementation_address")
                    if isinstance(proxy, dict)
                    else None
                )
                if implementation:
                    implementation_code = rpc_call(
                        RPC_URLS[chain_id], "eth_getCode", [implementation, "latest"]
                    )
                    if not isinstance(implementation_code, str) or implementation_code in {
                        "0x",
                        "0x0",
                    }:
                        errors.append(
                            f"{record['id']}: no bytecode at referenced implementation "
                            f"{implementation} on chain {chain_id}"
                        )
            counts[chain_id] = len(records)
        except (OSError, URLError, TimeoutError, ValueError, RuntimeError) as error:
            errors.append(f"{NETWORKS[chain_id]} RPC check failed: {error}")
    return errors, counts


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check-rpc",
        action="store_true",
        help="check the expected Base chain IDs and bytecode for curated static contracts",
    )
    args = parser.parse_args()
    registry_dir = SKILL_ROOT / "data" / "defi"
    try:
        protocols = json.loads((registry_dir / "protocols.json").read_text(encoding="utf-8"))
        contracts = json.loads((registry_dir / "contracts.json").read_text(encoding="utf-8"))
        sources = json.loads((registry_dir / "sources.json").read_text(encoding="utf-8"))
        vaults, has_vault_snapshot = load_optional_vault_snapshot(
            registry_dir / "vaults.json"
        )
        discovery = json.loads((registry_dir / "discovery.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"DeFi registry validation failed: {error}", file=sys.stderr)
        return 1
    errors = validate_registry(protocols, contracts)
    protocol_ids = {
        protocol.get("id") for protocol in protocols.get("protocols", [])
    }
    errors.extend(validate_source_registry(sources, protocol_ids))
    if has_vault_snapshot:
        errors.extend(validate_vault_snapshot(vaults))
    errors.extend(validate_discovery_registry(discovery, protocol_ids))
    if errors:
        print("DeFi registry validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    vault_summary = (
        f"{len(vaults['vaults'])} Beefy observations"
        if has_vault_snapshot
        else "Beefy snapshot not bundled"
    )
    print(
        f"DeFi registry valid ({len(contracts['contracts'])} static contracts, "
        f"{vault_summary}, {len(protocols['protocols'])} protocols)."
    )
    if args.check_rpc:
        errors, checked = check_rpc_presence(contracts["contracts"])
        if errors:
            print("Base RPC presence check failed:", file=sys.stderr)
            for error in errors:
                print(f"- {error}", file=sys.stderr)
            return 1
        print(f"RPC chain ID and bytecode checks passed: {checked}")
    else:
        print("RPC bytecode presence was not checked.")
    print(
        "Bytecode presence and source-code verification are independent; "
        "proxy implementation code presence does not prove the proxy points to it."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
