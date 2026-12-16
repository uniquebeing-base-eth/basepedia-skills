# Basepedia

Basepedia is an open-source set of Agent Skills for developers building on Base. It combines source-backed network and protocol guidance, contract and ecosystem data, read-only live-data tools, transaction-safety workflows, and a separate growth companion.

The package is organized for progressive loading: each skill routes to the smallest relevant reference instead of asking the agent to ingest the entire knowledge base.

> **Evidence before coverage.** Basepedia does not treat an address as safe or source-verified merely because it appears in a directory or explorer. Cached facts, official documentation, on-chain observations, explorer verification, derived data, third-party observations, and unknowns are kept distinct. The general contract catalog is intentionally incomplete; the 518 tokenized-stock records are a separate issuer API snapshot, not general Base contract coverage.

## Install

Install the repository's skills with the Skills CLI:

```sh
npx skills add uniquebeing-base-eth/basepedia-skills
```

The repository contains three independently routed skills:

| Skill | Purpose |
|---|---|
| [`basepedia`](skills/basepedia/SKILL.md) | Base network, builders, contracts, DeFi, stablecoins, ecosystem, funding, agents, governance, and safety |
| [`basepedia-growth`](skills/basepedia-growth/SKILL.md) | Product fit, UX, launch, growth, analytics, monetization, SEO, attribution, and treasury planning |
| [`basepedia-watch`](skills/basepedia-watch/SKILL.md) | Read-only upstream source checks and reviewable drift reports |

Claude plugin manifests and bounded plugin mirrors are maintained in [`plugin/`](plugin/) and [`plugin-growth/`](plugin-growth/). The repeated skill files in these folders are intentional distribution mirrors, checked against their source by CI; edit the canonical copies under `skills/`, not the mirrors. The large tokenized-stock snapshot stays in the full Skills CLI package and is omitted from the bounded core plugin mirror. These directories are not evidence that the plugins have been published to a marketplace.

## What it covers

### Base ecosystem and live sources

Start with Base's [documentation index](https://docs.base.org/llms.txt), [network guide](https://docs.base.org/get-started/connect-to-base), [builder resources](https://www.base.org/builders), and [ecosystem directory](https://www.base.org/ecosystem). Use the [official source registry](skills/basepedia/references/official-source-registry.md) to see collected Base and Coinbase/CDP entry points, retrieval notes, and known unresolved URLs.

Basepedia also documents public read-only sources, including DefiLlama for derived TVL observations, the Base public RPC, Coinbase's tokenized-stock API, and explorer endpoints. The Base ecosystem directory is a discovery source, not an endorsement of listed projects. Coinbase/CDP sources are official Coinbase resources, not Base protocol specifications.

### Builder setup and Base protocol behavior

Guidance covers Foundry, Hardhat, Viem, Wagmi, thirdweb, ContractKit, deployment and source verification, wallet chain switching, Base Sepolia workflows, OP Stack behavior, RPC limits, bridges, indexers, observability, and migration between compatible chains.

### Contracts, tokens, and DeFi

Contract records are maintained separately from tokenized-stock snapshots. The catalog records network, chain ID, source, bytecode check date, source verification status, proxy/implementation details, review date, caveats, and whether an address is canonical or third-party. Unknown evidence remains explicitly unknown.

DeFi guidance covers protocol discovery, integration checks, quotes and slippage, approvals, lending and vault risk, and bridge workflows. Protocol presence in a directory does not establish a current Base deployment, verified source, or safety.

### Stablecoins, payments, and tokenized stocks

References distinguish native USDC from legacy bridged assets, describe stablecoin orchestration and fiat on/off-ramp checks, and cover payment lifecycle and agentic payments at a high level. Tokenized-stock data is sourced from Coinbase's API and does not establish source-code verification, an individual's eligibility, or direct ownership of underlying shares.

### AI agents and transaction safety

The agent references cover CDP AgentKit discovery, Coinbase Wallet MCP, x402 buyers and sellers, ERC-8004 identity/reputation, and wallet custody considerations. Dedicated security guidance requires testnet-first development, simulation, chain/recipient/token/amount validation, spending limits, and human approval for deployment and mainnet signing. Private keys and API secrets must never enter prompts, logs, source control, or browser bundles.

### Funding, governance, and announcements

Grant and funding snapshots are explicitly time-sensitive; current eligibility and deadlines must be checked at the original program source. Governance guidance distinguishes official program rules from on-chain proposal observations and third-party interfaces. News and status references require dated primary-source confirmation.

### MiniPay and Celo boundary

MiniPay is Celo-specific. Basepedia includes a cross-ecosystem note to help avoid confusing MiniPay wallet behavior, chain settings, or contracts with Base-native functionality. Base applications should follow Base's own current documentation.

## Usage examples

- “Set up Foundry for Base Sepolia and show me the deployment and verification steps.”
- “What evidence do we have for this Base contract address: official docs, bytecode, and verified source?”
- “Compare native USDC and bridged USDC on Base, with sources.”
- “Show a safe x402 buyer flow and the wallet permissions it needs.”
- “What Base grants are listed, and what must I verify before applying?”
- “Run the read-only upstream watch and summarize blocked sources.”
- “Review my Base app launch plan for referral abuse and analytics gaps.”

## Repository structure

```text
skills/
  basepedia/                 Core Base skill, references, datasets, and scripts
  basepedia-growth/          Growth companion skill
  basepedia-watch/           Upstream watch skill and read-only runner
schemas/                     JSON schemas for contract and token records
tests/                       Fixture-based validation and packaging tests
plugin/                      Core Claude plugin manifest and bounded skill mirror
plugin-growth/               Growth Claude plugin manifest and skill mirror
.github/workflows/           Plugin mirror and skill-release checks
```

### Core reference map

| Area | References |
|---|---|
| Network and OP Stack | [`network-info.md`](skills/basepedia/references/network-info.md), [`op-stack-l2.md`](skills/basepedia/references/op-stack-l2.md) |
| Builder setup and migration | [`developer-guide.md`](skills/basepedia/references/developer-guide.md), [`migration.md`](skills/basepedia/references/migration.md) |
| Contracts and tokens | [`contracts.md`](skills/basepedia/references/contracts.md), [`contracts.json`](skills/basepedia/data/contracts.json), [`tokens.json`](skills/basepedia/data/tokens.json) |
| DeFi and stablecoins | [`defi-protocols.md`](skills/basepedia/references/defi-protocols.md), [`defi-integrations.md`](skills/basepedia/references/defi-integrations.md), [`stablecoins-and-ramps.md`](skills/basepedia/references/stablecoins-and-ramps.md) |
| Ecosystem and funding | [`ecosystem.md`](skills/basepedia/references/ecosystem.md), [`grants-funding.md`](skills/basepedia/references/grants-funding.md), [`news.md`](skills/basepedia/references/news.md) |
| AI agents and safety | [`ai-agents.md`](skills/basepedia/references/ai-agents.md), [`agent-wallet-security.md`](skills/basepedia/references/agent-wallet-security.md), [`transaction-workflows.md`](skills/basepedia/references/transaction-workflows.md), [`security-and-audit.md`](skills/basepedia/references/security-and-audit.md) |
| NFT, identity, indexing | [`nft-and-identity.md`](skills/basepedia/references/nft-and-identity.md), [`indexers-and-observability.md`](skills/basepedia/references/indexers-and-observability.md) |
| Tokenized stocks | [`tokenized-stocks.md`](skills/basepedia/references/tokenized-stocks.md), [`tokenized-stocks.json`](skills/basepedia/data/tokenized-stocks.json) |
| Official source research | [`official-source-registry.md`](skills/basepedia/references/official-source-registry.md), [`official-sources.json`](skills/basepedia/data/official-sources.json), [`live-data-sources.md`](skills/basepedia/references/live-data-sources.md) |
| Celo-only cross-ecosystem note | [`minipay.md`](skills/basepedia/references/minipay.md) |

The routing table in each skill's `SKILL.md` is the authoritative guide to which references to load for a task.

## Data, sources, and freshness

Machine-readable snapshots live in [`skills/basepedia/data/`](skills/basepedia/data/). They include contracts, tokens, protocols, ecosystem samples, grants, news, official sources, and Coinbase tokenized stocks.

Every cached snapshot can become stale. Check its `updated_at`, `retrieved_at`, or record-level review date and revisit the original source for current addresses, grant status, eligibility, protocol deployment, product availability, and announcement claims.

### Evidence labels

- **Official source**: a Base, Coinbase/CDP, issuer, or protocol-controlled source states the fact.
- **On-chain observation**: a node/RPC response observed state at a particular time.
- **Source-code verification**: an explorer or verification service reports a source match; this is separate from bytecode presence.
- **Derived**: normalized or calculated from source data, such as a third-party TVL estimate.
- **Third-party observation**: an ecosystem directory, indexer, or market-data service reports an entry.
- **Unknown / blocked**: not checked, unavailable, or not proven.

An official Base ecosystem listing is not a Base endorsement of the listed project. An official Coinbase API record is not proof of on-chain source verification or user eligibility.

## Live data and maintenance

### Read-only live checks

Run one live source check:

```sh
python skills/basepedia/scripts/live-data.py docs
python skills/basepedia/scripts/live-data.py defillama_chains
python skills/basepedia/scripts/live-data.py tokenized_stocks
```

### Crawl official source indexes

```sh
python skills/basepedia/scripts/crawl-official-sources.py \
  --limit 40 \
  --json /tmp/basepedia-official-sources.json
```

The crawler reads official source indexes and a bounded number of linked pages. It reports blocked or missing sources and does not automatically alter contract addresses, chain parameters, or signing configuration.

### Watch for upstream drift

```sh
python skills/basepedia-watch/watch.py \
  --json /tmp/basepedia-watch.json \
  --markdown /tmp/basepedia-watch.md \
  --pr-body /tmp/basepedia-watch-pr.md
```

The watch runner is currently read-only: it does not create branches or GitHub pull requests. Its generated PR body is a reviewable draft; humans must inspect the evidence and create/submit the PR. Address, chain, source-verification, grant, legal, or wallet-permission differences require human review.

### Refresh Coinbase tokenized-stock data

```sh
python skills/basepedia/scripts/update-assets.py
```

This updater reads the public Coinbase endpoint, follows its pagination token, normalizes records, and preserves a retrieval timestamp. It does not update the general contract list or assert on-chain presence or source-code verification.

## Validation and tests

Python 3.10+ is recommended; the scripts use the standard library and require no third-party Python packages.

```sh
python -m unittest discover -s tests -p 'test_*.py'
python skills/basepedia/scripts/validate-sources.py
python skills/basepedia/scripts/validate-contracts.py
python skills/basepedia/scripts/validate-markdown.py
```

Optional live Base Mainnet checks:

```sh
python skills/basepedia/scripts/validate-contracts.py --check-rpc
```

`--check-rpc` checks chain ID and non-empty bytecode for supported curated records. It is an on-chain presence check only; it does not establish identity, source verification, safety, or ownership.

The GitHub workflows check plugin mirror consistency, plugin manifest/skill versions, package text limits, and release tags. All automated jobs are validation or release metadata tasks; none signs or broadcasts transactions.

## Contribution and governance of data

Before adding or updating a record:

1. Prefer an official Base, Coinbase/CDP, issuer, or protocol source.
2. Record the direct source URL and retrieval/review date.
3. Keep official, on-chain, verified-source, derived, third-party, and unknown states separate.
4. Do not invent a missing address, chain parameter, deployment, grant status, or endorsement.
5. Add focused fixture tests when introducing a new data shape or validation behavior.
6. Require human review for addresses, chain IDs, proxy implementations, verification claims, eligibility, and signing permissions.

See [`CONTRIBUTING.md`](CONTRIBUTING.md), [`MIGRATION.md`](MIGRATION.md), and [`CHANGELOG.md`](CHANGELOG.md).

## License

MIT. See [`LICENSE`](LICENSE).
