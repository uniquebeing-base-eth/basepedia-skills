# Migration guide

Existing Basepedia users do not need to rename the `basepedia` skill or change installation commands. The new references are additive and routing is now narrower.

## Routing changes

- Contract questions now prefer `references/contracts.md`, `data/contracts.json`, and `data/tokens.json`.
- Stablecoins and ramps have a dedicated reference.
- Governance and agent-wallet security have dedicated references.
- Growth questions route to `skills/basepedia-growth/SKILL.md`.
- Upstream drift work routes to `skills/basepedia-watch/SKILL.md`.
- MiniPay remains in `references/minipay.md` and must not be interpreted as Base-native.

## Data changes

The regular token list now contains metadata in addition to source links. Contract records use explicit fields for chain, address, source, bytecode check date, source verification status, proxy details, review date, caveats, and address kind.

Consumers that assumed `tokens.json` was the only contract list should now inspect `contracts.json` as well. The absence of a record is not evidence that an address or protocol does not exist.

## Validation changes

Run all local validators and unit tests:

```sh
python skills/basepedia/scripts/validate-sources.py
python skills/basepedia/scripts/validate-contracts.py
python skills/basepedia/scripts/validate-markdown.py
python -m unittest discover -s tests -p 'test_*.py'
```

The optional RPC validator is separate and cannot prove source-code verification.
