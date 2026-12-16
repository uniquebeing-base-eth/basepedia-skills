# OP Stack behavior on Base

Base is an OP Stack L2, but application behavior must still be checked against current Base and OP Stack documentation.

## Production considerations

- Chain IDs differ: Base Mainnet `8453`; Base Sepolia `84532`.
- ETH is the native currency. WETH, ERC-20s, USDC, and bridged assets are distinct contract balances.
- Sequencer submissions and public RPC reads are best-effort. Provide fallback providers and status handling.
- Cross-domain messages, deposits, and withdrawals have asynchronous finality and proof rules.
- Withdrawals are not instant and must use current OP Stack withdrawal steps.
- L1 and L2 gas, fees, calldata, precompiles, and hardfork behavior can differ.
- Predeploy addresses are protocol infrastructure, not proof of source verification or safety.
- Reorg, block, receipt, log, and event-indexing assumptions require explicit design and monitoring.

Use:

- [Connect to Base](https://docs.base.org/get-started/connect-to-base)
- [OP Stack transaction docs](https://docs.optimism.io/stack/transactions)
- [OP Stack difference guide](https://docs.optimism.io/stack/differences)
- [Base bridge features](https://docs.base.org/base-chain/network-information/base-bridge-features)

Verify live sequencer, RPC, hardfork, withdrawal, and proof behavior before deployment.
