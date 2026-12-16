# Contributing

Basepedia is a source-backed developer reference. Prefer correct, auditable information over a larger catalog.

## Source and verification rules

- Prefer the relevant Base or Coinbase documentation, an issuer’s own documentation, and primary protocol documentation.
- Include a source URL for every record. Record when a fact was checked.
- For contract records, distinguish (1) an official source naming an address, (2) observed bytecode on Base, and (3) verified source code on an explorer. These are separate claims.
- Do not infer source-code verification from an explorer page existing, an API listing, a token logo, or a token’s popularity.
- Do not invent missing fields. Use `null`, omit optional fields, or explicitly label an unknown.
- Do not classify a grant as open based on an old application link. Check the original program page and mark unknown status as unconfirmed.
- Distinguish an official announcement from third-party reporting. Include the publication date and original URL for news.
- Ecosystem directory entries are third-party projects; a listing is not an endorsement.
- For tokenized securities, distinguish the token from the underlying asset and retain issuer eligibility and jurisdiction notices.
- MiniPay is Celo-specific. Label MiniPay material as cross-ecosystem unless an official source establishes a Base-native integration.

## Data conventions

JSON files use UTF-8, two-space indentation, and a top-level `source`/`sources` field where applicable. EVM addresses must be `0x` followed by 40 hexadecimal characters and belong to Base Mainnet (`chain_id: 8453`) unless a record explicitly says otherwise.

Keep dynamic records timestamped. Use ISO 8601 UTC timestamps for generated snapshots. The tokenized-stocks updater preserves Coinbase API fields and sets an explicit retrieval timestamp; it does not assert source-code verification.

## Validation

Run:

```sh
python skills/basepedia/scripts/validate-sources.py
python skills/basepedia/scripts/validate-contracts.py
```

Use `--check-rpc` for a live chain ID and bytecode check when RPC access is available. The RPC check cannot establish explorer source-code verification; that requires separate evidence from the explorer or a trusted verification API.
