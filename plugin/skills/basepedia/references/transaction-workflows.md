# Transaction planning and signing workflows

Use this workflow for direct transactions and agent-initiated workflows.

## Before simulation

- Confirm Base Mainnet chain ID `8453` or Base Sepolia `84532`.
- Confirm recipient, contract, asset, decimals, amount, nonce, deadline, and approvals.
- Resolve the exact ABI and contract source from primary documentation.
- Classify the operation as read-only, testnet, privileged, bridge, or mainnet.

## Before signing

1. Simulate the transaction with the exact chain, account, and state.
2. Validate decoded calldata and all balance/allowance changes.
3. Reject unknown selector, recipient, allowance, or oracle behavior.
4. Check slippage, deadline, fee, and finality.
5. Require human approval for deployment and mainnet signing unless a documented, narrow, preapproved automation policy applies.

## Before broadcast

- Verify RPC and wallet chain ID.
- Check nonce and expected revert state.
- Use a dedicated signing environment and narrow wallet.
- Record transaction hash, source URL, receipt, explorer, and simulation result.
- Reconcile payment outcomes once; do not blindly retry ambiguous failures.

Private keys and API secrets must remain outside prompts, logs, source control, dashboards, and browser bundles.
