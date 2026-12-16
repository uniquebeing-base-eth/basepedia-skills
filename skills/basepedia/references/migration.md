# Migration from Base-compatible chains

Migration is product-specific. Do not assume contract addresses, ABIs, predeploys, bridged assets, or wallet behavior transfer between chains.

## Migration plan

1. Inventory all chain-dependent configuration, addresses, RPC URLs, explorer links, and testnet equivalents.
2. Verify target-chain deployment and source verification independently.
3. Map assets, permissions, allowances, delegated roles, and ownership.
4. Check bridge or canonical-asset mappings separately for source and destination chains.
5. Add chain ID and environment guards to every signing and broadcast path.
6. Test deposits, withdrawals, retries, pauses, upgrades, and emergency exits on testnet.
7. Stage migration with limited balances and independent human approval.
8. Preserve rollback and incident-response steps for each network.

## Base compatibility checklist

- OP Stack behavior and withdrawal assumptions
- RPC and sequencer endpoint differences
- Native asset and WETH conventions
- Stablecoin issuance and bridge provenance
- Paymaster/account-abstraction support
- ERC-8021 attribution and ERC-8004 registry deployment
- Chain-specific contract addresses and proxy implementations
- Celo/MiniPay features stay separate and require Celo-specific testing

Never edit contract addresses or chain parameters automatically during migration.
