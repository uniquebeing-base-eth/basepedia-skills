---
name: basepedia
description: >-
  Source-backed developer guidance for building on Base: network setup, contract data, DeFi, funding,
  tokenized stocks, AI agents, MiniPay cross-ecosystem references, and Base ecosystem updates.
license: MIT
metadata:
  author: uniquebeing-base-eth
  version: "1.0.0"
---

# Basepedia

Help developers build safely and accurately on Base. Use the smallest relevant reference; do not load the entire knowledge base for a narrow question.

## Route by task

| Task | Read |
|---|---|
| Builder setup | [developer-guide.md](references/developer-guide.md), then [network-info.md](references/network-info.md) |
| Contract lookup or verification | [contracts.md](references/contracts.md), then `data/contracts.json` and `data/tokens.json` |
| DeFi contracts, markets, pools, vaults | [defi-protocols.md](references/defi-protocols.md), then the relevant files in `data/defi/` (`contracts.json`, `protocols.json`, `discovery.json`; use the live Beefy API when the optional `vaults.json` snapshot is not packaged) |
| DeFi transaction/integration patterns | [defi-integrations.md](references/defi-integrations.md), then only the relevant protocol record in `data/defi/` |
| Stablecoins or fiat ramps | [stablecoins-and-ramps.md](references/stablecoins-and-ramps.md), then [contracts.md](references/contracts.md) |
| Tokenized stocks | [tokenized-stocks.md](references/tokenized-stocks.md), then `data/tokenized-stocks.json` |
| Ecosystem discovery | [ecosystem.md](references/ecosystem.md), then `data/ecosystem.json` |
| Grants, accelerators, hackathons | [grants-funding.md](references/grants-funding.md), then `data/grants.json` |
| AI agents, AgentKit, Wallet MCP, ERC-8004, x402 | [ai-agents.md](references/ai-agents.md) |
| Agent security or transaction signing | [agent-wallet-security.md](references/agent-wallet-security.md), then [ai-agents.md](references/ai-agents.md) |
| Governance or delegation | [governance.md](references/governance.md) |
| L2/OP Stack behavior | [op-stack-l2.md](references/op-stack-l2.md) |
| Migration to/from Base-compatible chains | [migration.md](references/migration.md) |
| NFT, creator, identity, or registries | [nft-and-identity.md](references/nft-and-identity.md) |
| Subgraphs, indexers, logs, or RPC scaling | [indexers-and-observability.md](references/indexers-and-observability.md) |
| Transaction planning or signing | [transaction-workflows.md](references/transaction-workflows.md), then [agent-wallet-security.md](references/agent-wallet-security.md) |
| MiniPay/Celo (not Base-native) | [minipay.md](references/minipay.md) |
| Growth, launch, SEO, incentives | Load `../basepedia-growth/SKILL.md` |
| Documentation drift or upstream watch | Load `../basepedia-watch/SKILL.md` |
| Base status or announcements | [news.md](references/news.md), then `data/news.json` |
| Live source, API, RPC, or explorer lookup | [live-data-sources.md](references/live-data-sources.md) |
| Official Base/CDP source collection or crawl status | [official-source-registry.md](references/official-source-registry.md), then `data/official-sources.json` |
| Security review | [security-and-audit.md](references/security-and-audit.md) |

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
