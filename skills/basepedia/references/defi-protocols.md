# DeFi protocol directory

The starter data is in [`data/protocols.json`](../data/protocols.json). The [official Base ecosystem directory](https://www.base.org/ecosystem) is useful for discovering projects, but explicitly lists independent third-party products and does not endorse them. Confirm Base deployment and integration details in each protocol's own documentation before recommending an address or calling a contract.

## Initial research links

| Category | Protocol | Official documentation |
|---|---|---|
| DEX / liquidity | Aerodrome | [aerodrome.finance](https://aerodrome.finance/docs) |
| DEX | Uniswap | [Uniswap developer docs](https://docs.uniswap.org/) |
| Lending | Aave | [Aave developer docs](https://aave.com/docs) |
| Lending / vaults | Morpho | [Morpho docs](https://docs.morpho.org/) |
| Lending | Compound | [Compound docs](https://docs.compound.finance/) |

These links are discovery starting points, not attestations that every named deployment, market, pool, or contract is active on Base. The structured records intentionally omit addresses until a Base deployment is confirmed from authoritative sources.

## Integration checklist

Before writing an integration:

1. Select the protocol's official documentation for Base and the precise product/version.
2. Confirm chain ID, address, ABI, deployment status, and explorer source verification independently.
3. Read the protocol's current security, risk, and supported-asset guidance.
4. Use a documented SDK/API where available; do not infer an ABI from a name or symbol.
5. Treat rates, TVL, vault availability, and markets as live data, not static guarantees.

Future curation should cover DEXs, lending, yield and vaults, stablecoins, derivatives, prediction markets, bridges, liquid staking, and RWA using primary protocol sources.

Use [DeFi integration patterns](defi-integrations.md) for quotes, slippage, approvals, rewards, liquidity, and bridge safety.
