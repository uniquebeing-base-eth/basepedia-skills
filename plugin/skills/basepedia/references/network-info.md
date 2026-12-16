# Base network information

Source of truth: [Connect to Base](https://docs.base.org/get-started/connect-to-base) and the [Base docs index](https://docs.base.org/llms.txt). Check these before using network details in production.

| Network | Chain ID | Native currency | Public RPC | Explorer |
|---|---:|---|---|---|
| Base Mainnet | `8453` | ETH | `https://mainnet.base.org` | [Basescan](https://basescan.org) |
| Base Sepolia | `84532` | ETH | `https://sepolia.base.org` | [Sepolia Basescan](https://sepolia.basescan.org) |

Base documents a separate transaction-submission endpoint (`https://mainnet-sequencer.base.org` and `https://sepolia-sequencer.base.org`). Use it only to submit transactions, not for general RPC reads. Public endpoints are rate-limited and best-effort; Base advises using a dedicated RPC provider or operating a node for production throughput. Check current limitations in the [network guide](https://docs.base.org/get-started/connect-to-base).

## Viem

```ts
import { createPublicClient, http } from "viem";
import { base } from "viem/chains";

const client = createPublicClient({
  chain: base,
  transport: http("https://mainnet.base.org"),
});
```

For Base Sepolia, use `baseSepolia` from `viem/chains` and `https://sepolia.base.org`. Keep provider keys server-side; never expose them in a browser bundle.

## Wallet and explorer configuration

Use chain ID `8453` for Base Mainnet and `84532` for Base Sepolia. Confirm the chain ID returned by the connected provider before signing. Link transactions and contracts to `https://basescan.org` or `https://sepolia.basescan.org` respectively.

The Base documentation index and [Base skills repository](https://github.com/base/skills) are the current source for wallet, smart-account, account-abstraction, and new network features. Do not rely on outdated chain lists or third-party configuration snippets without checking them against those sources.

## Testnet

Base Sepolia is the Base test network. Find current faucet options at [Get Funds](https://docs.base.org/get-started/get-funds). Do not use testnet contract addresses or balances as production data.

Base also documents Vibenet as an experimental preview network. It is not a substitute for Base Sepolia or Mainnet; check the current [Base docs index](https://docs.base.org/llms.txt) before using it.
