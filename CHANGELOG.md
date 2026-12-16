# Changelog

## Unreleased

- Added a read-only upstream-watch runner that reports source reachability, RPC chain ID,
  cached snapshot dates, and blocked/blocked-by-review states without changing contracts or chain data.
- Added bounded watch PR-description output and explicit mechanical/human-review change categories.
- Added an official source registry and read-only crawler for Base and CDP primary sources.
- Added versioned Claude plugin manifests and mirrors for Basepedia and Basepedia Growth.

- Expanded operational builder coverage for OP Stack behavior, DeFi integrations, NFT and identity tooling,
  subgraphs/indexers, migration, observability, and transaction workflows.
- Added Base deployment metadata and consistency validation for protocol records.
- Added read-only Base Mainnet/Sepolia RPC, Basescan, and Blockscout live-source targets.

- Added narrow task routing for builders, contracts, DeFi, stablecoins, funding, agents, governance, growth, watch, and security.
- Added machine-readable OP Stack, stablecoin, and token contract records with explicit evidence fields.
- Added JSON schemas and contract, source, duplicate, ticker, Markdown, and chain validation.
- Added read-only live-data query examples and explicit source, cache, auth, pagination, and authority metadata.
- Added Basepedia Growth and Basepedia upstream-watch companion skills.
- Added agent-wallet signing controls and separate Celo/MiniPay routing.
- Added migration guidance and fixture-based unit tests.
- Corrected Base Sepolia Viem usage to `baseSepolia`.
