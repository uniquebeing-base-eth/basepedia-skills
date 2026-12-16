# Stablecoins and fiat ramps

Use official issuer and provider documentation for supported networks and assets. Stablecoin availability, transfer restrictions, redemption, reserve, and fiat-ramp terms change.

## Stablecoin orchestration

- Confirm native USDC versus legacy bridged USDC before selecting an address or migration path.
- Validate chain ID, address, decimals, permit support, allowance, and paused state.
- Prefer balances and quotes from live authoritative providers.
- Simulate mint, deposit, transfer, redemption, and bridge flows on Base Sepolia where offered.
- Use slippage and deadline limits for swaps and report expected versus received amounts.
- Keep business, compliance, sanctions, and eligibility review outside this skill.

## Base source links

- [USDC contract addresses](https://developers.circle.com/stablecoins/usdc-contract-addresses)
- [Base bridge and ecosystem guidance](https://docs.base.org/base-chain/network-information/ecosystem-bridges)
- [Base stablecoin resources](https://docs.base.org/)

No source-backed contract record should be called safe or verified merely because it is in this package.
