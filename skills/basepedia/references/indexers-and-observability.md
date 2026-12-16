# Subgraphs, indexers, event logs, and RPC scaling

Use on-chain logs and documented RPC methods as the source of truth. Derived indexers require lag, reorg, and completeness checks.

## Design checklist

- Pin network, chain ID, contract address, start block, ABI, event signatures, and indexing version.
- Define reorg depth, restart behavior, duplicate events, and late log handling.
- Paginate RPC/log/API results and stop on repeated cursors.
- Separate final RPC data from pending or indexer-derived observations.
- Monitor indexing lag, failed handlers, RPC 429/5xx rates, and backfill duration.
- Cache only for the documented freshness interval.
- Use independent RPC providers or nodes for production availability.

## Observability

Correlate:

- Transaction hash and chain
- Block and confirmation state
- Deployed contract and implementation
- Sender, recipient, token, amount, nonce, and revert reason
- RPC/provider and explorer response
- Indexer cursor and last indexed block
- Source verification and bytecode observation timestamps

Do not expose API keys, private keys, or secrets in dashboards, logs, or traces.
