# Basepedia

Basepedia is an open-source Agent Skill for developers building on Base. It combines concise workflow guidance with source-linked references for Base infrastructure, contracts, protocols, funding, tokenized stocks, AI agents, and the wider ecosystem.

> **Data quality comes before coverage.** The current contract list is a small, sourced starter set, not a claim of 150+ verified contracts. A listed address is not automatically bytecode-confirmed or source-code-verified. See [contract data](./skills/basepedia/references/contracts.md) for the status definitions and [contributing](./CONTRIBUTING.md) for evidence requirements.

## Install

```sh
npx skills add uniquebeing-base-eth/basepedia-skills
```

The skill is in `skills/basepedia/` and follows the Agent Skills directory convention. Compatible agents that discover skills from this repository can install it using the Skills CLI. To ask for live Base documentation, connect the official [Base docs MCP server](https://docs.base.org/mcp) or consult the [Base documentation index](https://docs.base.org/llms.txt).

## Use

After installation, ask your coding agent questions such as:

- “Configure Foundry for Base Sepolia and show me the official deployment steps.”
- “What is the official USDC address on Base, and what is its verification status here?”
- “Find Coinbase tokenized stocks on Base and explain the jurisdiction limits.”
- “What funding programs are listed by Base, and are they accepting applications now?”
- “Show me a source-backed Base AI payment integration.”

## Contents

- [`skills/basepedia/SKILL.md`](./skills/basepedia/SKILL.md) — concise routing instructions and guardrails.
- [`skills/basepedia/references/`](./skills/basepedia/references/) — task-specific documentation, loaded progressively.
- [`skills/basepedia/data/`](./skills/basepedia/data/) — machine-readable records packaged with the installable skill.
- [`skills/basepedia/scripts/`](./skills/basepedia/scripts/) — data validation and an updater for the official Coinbase Tokenized Stocks API.
- [`skills/basepedia-growth/SKILL.md`](./skills/basepedia-growth/SKILL.md) — Base-specific growth and launch guidance.
- [`skills/basepedia-watch/SKILL.md`](./skills/basepedia-watch/SKILL.md) — bounded upstream-drift and watch workflow.
- [`schemas/`](./schemas/) — JSON schemas for contract and token records.
- [`plugin/`](./plugin/) — versioned Claude plugin mirror for the Basepedia core skill.
- [`plugin-growth/`](./plugin-growth/) — versioned Claude plugin mirror for Basepedia Growth.

## Data maintenance

Run the local checks with Python 3.10+ and no third-party packages:

```sh
python skills/basepedia/scripts/validate-sources.py
python skills/basepedia/scripts/validate-contracts.py
```

Check curated-token bytecode and the RPC chain ID when a Base RPC is reachable:

```sh
python skills/basepedia/scripts/validate-contracts.py --check-rpc
```

Refresh tokenized-stock records from Coinbase’s official, read-only API:

```sh
python skills/basepedia/scripts/update-assets.py
```

The updater writes the retrieved time and normalizes documented API fields while keeping issuer listing separate from on-chain existence and source-code verification. It requires network access. It does not update the regular token list or classify contracts as verified.

## Scope and status

Basepedia is a knowledge repository, not a website or a trading product. The references prioritize Base and Coinbase primary sources; third-party ecosystem listings are explicitly not endorsements. Dynamic information (grants, availability, tokenized stocks, upgrades, and news) must be checked at its original source before it is presented as current.

Initial references are deliberately conservative. In particular, MiniPay is a Celo product and is documented only as a cross-ecosystem integration reference. No grant is marked open without an explicit current status check, and no stock token is described as direct ownership of a share.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for the source, verification, freshness, and data-format requirements.

## License

MIT. See [LICENSE](./LICENSE).
