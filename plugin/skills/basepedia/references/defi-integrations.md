# DeFi integration patterns

Confirm the protocol, market, asset, chain ID, and exact contract deployment from primary documentation before coding. Static directory entries are discovery aids only.

## Swap and liquidity

- Read live quotes from the protocol's documented router or quoting API.
- Validate input/output assets, decimals, route, recipient, deadline, and minimum output.
- Bound slippage and do not silently accept an unexpected route or approval.
- Simulate on Base Sepolia or a fork before mainnet.
- Monitor allowance changes and reject unlimited approvals when a bounded approval is sufficient.
- Record pool IDs, fee tiers, hooks, and LP position NFT contracts separately.

## Lending and vaults

- Verify asset, market, debt, collateral, oracle, liquidation, pause, and supply/borrow caps.
- Use live on-chain state and indexer observations for risk calculations.
- Disclose oracle and liquidity risks; do not infer yield safety from APY or TVL.
- Review vault migrations, withdrawal queues, performance fees, and emergency controls.

## Bridges

- Identify both source and destination chain IDs, finality, proof delay, relayer, canonical bridge, and fee.
- Never optimize for speed when that weakens withdrawal or replay protection.
- Simulate and test failed/duplicate messages on testnet.
- Record chain, deposit/withdrawal hash, and finality state.

Official starting sources:

- [Base bridge docs](https://docs.base.org/base-chain/network-information/ecosystem-bridges)
- [Aerodrome docs](https://aerodrome.finance/docs)
- [Uniswap developer docs](https://docs.uniswap.org/)
- [Aave docs](https://aave.com/docs)
- [Morpho docs](https://docs.morpho.org/)
