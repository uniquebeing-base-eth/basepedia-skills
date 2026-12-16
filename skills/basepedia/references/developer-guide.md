# Base developer guide

Base is an EVM chain: standard Ethereum libraries and Solidity tooling apply. For current Base-specific changes, consult the official [Base docs index](https://docs.base.org/llms.txt), [Base skills](https://github.com/base/skills), and [smart-contract deployment guide](https://docs.base.org/build-on-base/deploy-a-smart-contract).

## Foundry

Install Foundry using its official [installation guide](https://getfoundry.sh/introduction/installation/), then initialize a project:

```sh
forge init my-base-contracts
cd my-base-contracts
```

Example `foundry.toml`:

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]

[rpc_endpoints]
base = "${BASE_RPC_URL}"
base_sepolia = "${BASE_SEPOLIA_RPC_URL}"
```

Set RPC URLs through environment variables, store deployment keys using a secure Foundry keystore, and deploy to Base Sepolia first. Follow Base’s current [deployment and verification instructions](https://docs.base.org/build-on-base/deploy-a-smart-contract). Never paste a private key into a committed config file or a command history.

Base's native B20 behavior may require a recent Foundry release and a Base-aware local EVM. Check the deployment guide for its currently required version and hardfork settings; do not assume a generic local EVM implements Base-specific precompiles.

## Hardhat

Use the maintained [Hardhat documentation](https://hardhat.org/docs) and current Base network values from [network-info.md](network-info.md). Keep RPC URLs and private keys in environment variables or a secrets manager. Verify contracts using the official explorer's current plugin/API instructions; deployment does not itself verify source code.

## Viem and Wagmi

- [Viem](https://viem.sh/) provides typed EVM clients and actions.
- [Wagmi](https://wagmi.sh/) provides React hooks and wallet connections.
- Use the `base` and `baseSepolia` chain definitions from `viem/chains` where appropriate, and check the RPC/provider defaults in the library version you install.
- Confirm wallet chain ID before transaction signing and show pending, success, and failure states.

## Builder Codes and ERC-8021

Base uses Builder Codes for transaction attribution. Follow the [official Builder Codes overview](https://docs.base.org/specifications/builder-codes/overview) and the [Base developer skills](https://github.com/base/skills) for the selected framework. The current docs say on-chain code minting is paused and warn against relying on the registry for payouts or application logic. Attribution is not a substitute for correct user consent, transaction validation, or security review.

## Deploy and verify

1. Build and test locally.
2. Deploy to Base Sepolia using Base's [current guide](https://docs.base.org/build-on-base/deploy-a-smart-contract).
3. Check the transaction and deployed bytecode on the correct explorer.
4. Verify source code separately using the explorer's current verifier workflow.
5. Promote to Mainnet only after testing with production settings and keys secured.

An explorer listing proves neither contract safety nor verified source code. Record the network, chain ID, address, deployment transaction, source URL, and source-code verification result separately.

## Account abstraction and sponsorship

Account abstraction, smart accounts, and sponsorship products change quickly. Start from the [Base docs index](https://docs.base.org/llms.txt), the [Base skills repository](https://github.com/base/skills), and official wallet/provider documentation. Verify supported chains, paymaster policy, SDK versions, and sponsorship limits before implementing; do not assume a provider's Ethereum Mainnet support includes Base.
