#!/usr/bin/env python3
"""Validate source URL syntax and required metadata in Basepedia JSON data."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit


SKILL_ROOT = Path(__file__).resolve().parents[1]
DATASETS = {
    "official-sources.json": ("sources", "source_url"),
    "contracts.json": ("contracts", "source_url"),
    "tokens.json": ("tokens", "sources"),
    "tokenized-stocks.json": ("tokens", "source_urls"),
    "protocols.json": ("protocols", "sources"),
    "ecosystem.json": ("projects", "sources"),
    "grants.json": ("opportunities", "source"),
    "news.json": ("entries", "source_url"),
}
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}(?:T.*Z)?$")


def is_https_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
    except ValueError:
        return False
    return parsed.scheme == "https" and bool(parsed.netloc)


def record_sources(record: dict, source_field: str) -> list:
    value = record.get(source_field)
    if source_field in {"sources", "source_urls"}:
        return value if isinstance(value, list) else []
    return [value] if value else []


def main() -> int:
    errors = []
    for filename, (collection_name, source_field) in DATASETS.items():
        path = SKILL_ROOT / "data" / filename
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            errors.append(f"{path.relative_to(SKILL_ROOT)}: {error}")
            continue

        if not isinstance(data, dict):
            errors.append(f"{filename}: top-level JSON value must be an object")
            continue
        records = data.get(collection_name)
        if not isinstance(records, list):
            errors.append(f"{filename}: '{collection_name}' must be an array")
            continue
        if not data.get("updated_at"):
            errors.append(f"{filename}: missing updated_at")
        elif not DATE_PATTERN.fullmatch(str(data["updated_at"])):
            errors.append(f"{filename}: invalid updated_at {data['updated_at']!r}")

        for index, record in enumerate(records):
            if not isinstance(record, dict):
                errors.append(f"{filename}: record {index} must be an object")
                continue
            label = (
                record.get("name")
                or record.get("symbol")
                or record.get("token_symbol")
                or record.get("program")
                or record.get("headline")
                or f"record {index}"
            )
            sources = record_sources(record, source_field)
            if not sources:
                errors.append(f"{filename} ({label}): missing {source_field}")
            if filename == "news.json":
                date_source = record.get("publication_date_source")
                if not date_source:
                    errors.append(f"{filename} ({label}): missing publication_date_source")
                else:
                    sources.append(date_source)
            for source in sources:
                if not is_https_url(source):
                    errors.append(f"{filename} ({label}): invalid HTTPS source URL: {source!r}")

        if filename in {"tokens.json", "tokenized-stocks.json"} and data.get("chain_id") != 8453:
            errors.append(f"{filename}: chain_id must be 8453")

    protocols_path = SKILL_ROOT / "data" / "protocols.json"
    try:
        protocols = json.loads(protocols_path.read_text(encoding="utf-8"))
        for index, record in enumerate(protocols.get("protocols", [])):
            if record.get("base_chain_id") != 8453:
                errors.append(f"protocols.json (record {index}): base_chain_id must be 8453")
            if not record.get("base_deployment_status"):
                errors.append(f"protocols.json (record {index}): missing base_deployment_status")
            if not isinstance(record.get("contracts"), list):
                errors.append(f"protocols.json (record {index}): contracts must be an array")
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"protocols.json: {error}")

    if errors:
        print("Source validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Source metadata valid across {len(DATASETS)} datasets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
