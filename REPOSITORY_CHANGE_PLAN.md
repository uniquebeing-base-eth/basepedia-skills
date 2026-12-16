# Repository change plan

## Phase 1: evidence and contract foundation

1. Upgrade narrow routing in `skills/basepedia/SKILL.md`.
2. Add structured Base contract records and JSON schemas.
3. Strengthen source, address, duplicate, chain, and Markdown validation.
4. Add focused fixture-based unit tests.
5. Add live-data metadata and read-only query examples.

## Phase 2: operational builder toolkit

1. Expand builder, stablecoin, governance, security, and agent-wallet references.
2. Add stablecoin, DeFi, NFT, indexer, paymaster, migration, and observability checklists.
3. Improve deployment and verification examples.

Progress: Base-specific OP Stack, DeFi, NFT/identity, indexer/observability, migration,
and transaction-workflow references are now separate from the core skill and loaded through
narrow routing.

## Phase 3: companion skills

1. Add `skills/basepedia-growth/` for Base-specific growth work.
2. Add `skills/basepedia-watch/` for upstream and drift review.
3. Keep MiniPay references under Celo-only routing.

Progress: `basepedia-growth` and `basepedia-watch` exist, with watch now providing a
read-only JSON/Markdown source report and explicit blocked/review states.
Current status: Phase 3 implementation is active; Phase 2 is complete.

## Phase 4: maintenance automation

1. Add mechanical live checks for docs, RPC, status, DefiLlama, explorers, and official APIs.
2. Require human review for addresses, chain parameters, verification, and legal status.
3. Generate one reviewable PR per watch run.

Status: Implementation active. The watch runner now covers mechanical versus human-review
categories and generates JSON, Markdown, and bounded PR-description output.
Completed: All four phases now have implementation artifacts. Remaining work is ongoing
curation and live upstream review, not a missing phase.

Official-source collection: A structured registry and read-only crawler now index the
official Base/CDP starting collection, record retrieval and cache metadata, and explicitly
retain blocked or 404 URLs for human review.

Plugin distribution: Core and Growth manifests, skill mirrors, mirror validation, text-size
guards, and versioned release tags are now in place. The large tokenized-stock snapshot
remains in the source skill and is excluded from the bounded core plugin mirror.

## Priority order

Live evidence and transaction safety are prerequisites. Contract metadata, narrow routing, and validation come before broad ecosystem or protocol coverage. Ambiguous or security-sensitive facts remain unknown until primary evidence is available.
