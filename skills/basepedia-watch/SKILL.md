---
name: basepedia-watch
description: >-
  Run source-backed upstream checks for Basepedia documentation, network values, contracts,
  ecosystem data, grants, status, announcements, and agent tooling.
license: MIT
metadata:
  author: uniquebeing-base-eth
---

# Basepedia upstream watch

Run the smallest bounded upstream review. Compare live facts with cached JSON and references; update only mechanical, unambiguous differences.

## Check order

1. Base docs index and network guide.
2. Base public RPC chain ID and bytecode presence; keep this separate from source verification.
3. Contracts in `data/contracts.json` and `data/tokens.json`; never edit addresses or chain parameters automatically.
4. Ecosystem and protocol listings.
5. Grant, accelerator, hackathon, and funding status.
6. Status page and official announcements.
7. Coinbase tokenized-stock API and snapshot pagination.
8. CDP, AgentKit, Wallet MCP, x402, ERC-8004, and ERC-8021 documentation.
9. MiniPay references for Celo-only drift.
10. Broken links and stale snapshot/retrieval dates.

## Safety rules

- Update mechanical fields only: links, status text, timestamps, pagination normalization, and clearly named snapshot values.
- Require human review for contract addresses, chain IDs, source-verification claims, bytecode differences, proxy implementations, grants, and legal eligibility.
- Preserve the last known good snapshot on blocked or partial sources.
- Report blocked sources as blocked; do not infer success or failure.
- Produce one reviewable PR with a bounded diff and validation notes.
- Never commit credentials or transaction-signing configuration.

Run local validation:

```sh
python skills/basepedia/scripts/validate-sources.py
python skills/basepedia/scripts/validate-contracts.py
python skills/basepedia/scripts/validate-markdown.py
python -m unittest discover -s tests -p 'test_*.py'
```

Generate a read-only review report:

```sh
python skills/basepedia-watch/watch.py \
  --json /tmp/basepedia-watch.json \
  --markdown /tmp/basepedia-watch.md \
  --pr-body /tmp/basepedia-watch-pr.md
```

The report only fetches public sources and records HTTP/RPC failures. It does not edit
contracts, JSON snapshots, chain parameters, or transaction state.
