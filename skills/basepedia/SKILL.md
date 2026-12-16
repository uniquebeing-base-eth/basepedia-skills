---
name: basepedia
description: >-
  Source-backed developer guidance for building on Base: network setup, contract data, DeFi, funding,
  tokenized stocks, AI agents, MiniPay cross-ecosystem references, and Base ecosystem updates.
license: MIT
metadata:
  author: uniquebeing-base-eth
---

# Basepedia

Help developers build safely and accurately on Base. Use the smallest relevant reference; do not load the entire knowledge base for a narrow question.

## Route by task

| Task | Read |
|---|---|
| Network, RPC, explorers, wallets | [network-info.md](references/network-info.md) |
| Foundry, Hardhat, Viem, Wagmi, deployment, Builder Codes | [developer-guide.md](references/developer-guide.md) |
| Token addresses and verification status | [contracts.md](references/contracts.md), then `data/tokens.json` |
| Coinbase tokenized stocks | [tokenized-stocks.md](references/tokenized-stocks.md), then `data/tokenized-stocks.json` |
| Protocol integrations | [defi-protocols.md](references/defi-protocols.md), then `data/protocols.json` |
| Base project discovery | [ecosystem.md](references/ecosystem.md), then `data/ecosystem.json` |
| Grants, accelerators, quests | [grants-funding.md](references/grants-funding.md), then `data/grants.json` |
| Agent wallets, AgentKit, x402, identity | [ai-agents.md](references/ai-agents.md) |
| MiniPay | [minipay.md](references/minipay.md) |
| Announcements | [news.md](references/news.md), then `data/news.json` |
| Current source indexes and live data | [live-data-sources.md](references/live-data-sources.md) |

## Operating rules

- Treat Base’s official docs at <https://docs.base.org/llms.txt> and its live docs MCP at <https://docs.base.org/mcp> as the starting point for current Base documentation.
- Give original source links with answers. Separate sourced fact, inference, and unknown.
- Never invent contract addresses or imply that an address is source-code-verified merely because it exists on an explorer. Explain the difference between official documentation, on-chain bytecode, and verified source code.
- Contract lists in this repository are not guaranteed exhaustive. Do not present the starter token list as meeting the 150+ target.
- Recheck original sources for current RPC guidance, token listings, grant status, eligibility, deadlines, stock availability, and announcements. Static records are snapshots.
- Tokenized-stock tokens represent issuer-defined economic/legal interests; do not say that a holder necessarily directly owns the underlying stock. State jurisdiction restrictions and distinguish the token’s issuer from the stock issuer.
- Do not describe third-party ecosystem directory entries as endorsed by Base.
- MiniPay is Celo-specific. Do not present its chain, wallet, or contract behavior as native Base functionality.
- For any transaction, deployment, or agent wallet, keep private keys and credentials secret and use testnet for initial testing.

## Current coverage

This repository is an actively curated foundation, not a complete directory. A missing record means “not yet curated,” not “does not exist.” Use the live primary sources in `references/live-data-sources.md` to fill gaps and confirm time-sensitive information.
