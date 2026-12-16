#!/usr/bin/env python3
"""Refresh Coinbase tokenized-stock records from its public official API."""

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


SKILL_ROOT = Path(__file__).resolve().parents[1]
OUTPUT = SKILL_ROOT / "data" / "tokenized-stocks.json"
API_URL = "https://api.coinbase.com/v1/tokenized-stocks"
API_DOCS = "https://docs.base.org/sdks/tokenized-stocks/overview"
BASE_DOCS = "https://docs.base.org/build-on-base/integrate-defi/list-tokenized-stocks"
ADDRESS_LENGTH = 42
ADDRESS_PATTERN = re.compile(r"^0x[0-9a-fA-F]{40}$")


def fetch_page(page_token: str | None) -> dict:
    query = {"page_size": "500"}
    if page_token:
        query["page_token"] = page_token
    request = Request(
        f"{API_URL}?{urlencode(query)}",
        headers={"Accept": "application/json", "User-Agent": "Basepedia asset updater"},
    )
    try:
        with urlopen(request, timeout=30) as response:
            payload = json.load(response)
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Could not retrieve Coinbase tokenized-stock data: {error}") from error
    if not isinstance(payload, dict) or not isinstance(payload.get("tokens"), list):
        raise RuntimeError("Coinbase API response did not contain a tokens array")
    return payload


def normalize_token(item: dict, retrieved_at: str) -> dict:
    address = item.get("contract_address")
    symbol = item.get("symbol")
    name = item.get("name")
    decimals = item.get("decimals")
    if not isinstance(address, str) or len(address) != ADDRESS_LENGTH or not ADDRESS_PATTERN.fullmatch(address):
        raise RuntimeError(f"Coinbase API returned an invalid contract address: {address!r}")
    if not isinstance(symbol, str) or not isinstance(name, str):
        raise RuntimeError(f"Coinbase API returned a token without name/symbol: {item!r}")
    if not isinstance(decimals, int) or not 0 <= decimals <= 255:
        raise RuntimeError(f"Coinbase API returned invalid decimals for {symbol}")

    stock_ticker = symbol[:-1] if symbol.endswith("c") else None
    return {
        "company_name": name,
        "stock_ticker": stock_ticker,
        "token_symbol": symbol,
        "address": address,
        "decimals": decimals,
        "total_supply": item.get("total_supply"),
        "isin": item.get("isin"),
        "adgm_isin": item.get("adgm_isin"),
        "multiplier": item.get("multiplier"),
        "nav_price": item.get("nav_price"),
        "nav_price_updated_at": item.get("nav_price_updated_at"),
        "paused_features": item.get("paused_features"),
        "icon_url": item.get("icon_url"),
        "deployment_date": None,
        "first_mint_date": item.get("first_mint_date"),
        "issuer": "Coinbase Onchain SPV Ltd",
        "underlying_asset": f"Economic interest relating to shares of {name}; not a statement of direct share ownership",
        "availability_restrictions": "Coinbase documentation states product availability is limited to eligible persons in jurisdictions outside the United States; confirm current terms and eligibility with the issuer.",
        "source_code_verification_status": "not_asserted_by_api",
        "last_checked": retrieved_at,
        "source_urls": [API_URL, API_DOCS, BASE_DOCS],
    }


def main() -> int:
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    records = []
    page_token = None
    seen_tokens = set()

    while True:
        payload = fetch_page(page_token)
        for item in payload["tokens"]:
            if not isinstance(item, dict):
                raise RuntimeError("Coinbase API returned a non-object token record")
            record = normalize_token(item, retrieved_at)
            key = record["address"].lower()
            if key in seen_tokens:
                raise RuntimeError(f"Coinbase API returned duplicate contract address: {record['address']}")
            seen_tokens.add(key)
            records.append(record)

        next_token = payload.get("next_page_token")
        if not next_token:
            break
        if next_token == page_token:
            raise RuntimeError("Coinbase API returned a repeated pagination token")
        page_token = next_token

    output = {
        "chain_id": 8453,
        "source": API_URL,
        "source_docs": API_DOCS,
        "updated_at": retrieved_at[:10],
        "retrieved_at": retrieved_at,
        "verification_note": "Official Coinbase API listing is not an assertion of on-chain bytecode presence or explorer source-code verification.",
        "tokens": records,
    }
    OUTPUT.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} Coinbase tokenized-stock records to {OUTPUT.relative_to(SKILL_ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
