# DeFi protocol directory and contract registry

The network-scoped DeFi contract registry is in [`data/defi/`](../data/defi/):

- `protocols.json` records coverage status separately for Base Mainnet (`8453`) and Base Sepolia (`84532`).
- `contracts.json` contains curated, network-specific contract records, supporting roles beyond each protocol's primary contract.
- `vaults.json`, when present, is a dated Beefy API snapshot. The large snapshot is kept in the source repository and omitted from the size-limited plugin package; plugin users should use the documented live API/discovery mechanism instead. It is a third-party observation, not an endorsement, audit, or source-verification claim.
- `sources.json` records source retrieval policy and fingerprints.
- `discovery.json` documents how to find dynamic markets, pools, and vaults without treating each instance as a static deployment.

## Evidence and safety

Records retain official protocol documentation or repository URLs, chain IDs, Base explorer links, source-verification state, bytecode-check state, proxy information, deployment status, last-review timestamps, and caveats. A source URL supporting an address is not proof of bytecode presence or explorer source verification. Registry inclusion is not a safety assessment or Base endorsement.

The static list is intentionally not an exhaustive enumeration of every pool, market, vault, or strategy. Some systems use singleton contracts with IDs; others create contracts through factories. Use the protocol's documented discovery mechanism and chain-specific registry, then independently verify candidates before integration.

## Refresh and validation

The refresh command is read-only and reports changed/blocked sources and Beefy API differences; it never replaces addresses:

```sh
python skills/basepedia/scripts/refresh-defi-registry.py --check-live
```

Validate registry metadata without network access:

```sh
python skills/basepedia/scripts/validate-defi-registry.py
```

Optionally check the public Base RPC chain ID and bytecode presence for each record and any referenced proxy implementation:

```sh
python skills/basepedia/scripts/validate-defi-registry.py --check-rpc
```

RPC presence is an independent observation and never changes source-verification status. It also does not prove a proxy currently points to the listed implementation. A failed or partial lookup must remain explicitly failed/blocked; it is not evidence that a deployment was removed.

## Integration checklist

Before writing an integration:

1. Select a record for the exact network, product, and protocol version.
2. Confirm chain ID, address, ABI, deployment status, and explorer source verification independently.
3. Use `discovery.json` for dynamic markets/pools and preserve its authentication, pagination, rate-limit, cache, and failure notes.
4. Read the protocol's current security, risk, and supported-asset guidance.
5. Use a documented SDK/API where available; do not infer an ABI from a name or symbol.
6. Treat rates, TVL, vault availability, and markets as live data, not static guarantees.
7. Test on Base Sepolia first. Simulate transactions and require human approval before deployment or signing.

Use [DeFi integration patterns](defi-integrations.md) for quotes, slippage, approvals, rewards, liquidity, and bridge safety.
