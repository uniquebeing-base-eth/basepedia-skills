# AI agent infrastructure on Base

Use the [Base resources for AI agents](https://docs.base.org/get-started/resources-for-ai-agents) as the current Base-first entry point. It links the docs MCP, static indexes, and installable skills. The official Base skills repository is [base/skills](https://github.com/base/skills).

## Building blocks

- **AgentKit:** Coinbase's open-source toolkit for agentic applications. Start at the [AgentKit repository](https://github.com/coinbase/agentkit) and follow its current documentation and network support matrix. Do not assume SDK APIs from older tutorials remain current.

The historical CDP URL `https://docs.cdp.coinbase.com/agent-kit/docs/welcome` currently
returns 404. Do not present it as a live AgentKit route. Resolve current CDP AgentKit,
Wallet MCP, SDK, and x402 paths from the official
[CDP documentation index](https://docs.cdp.coinbase.com/llms.txt) and the official
[x402 overview](https://docs.cdp.coinbase.com/x402/welcome.md).
- **Payments / x402:** Base documents [accepting micropayments](https://docs.base.org/build-on-base/accept-payments/accept-micropayments) and [paying per API request](https://docs.base.org/build-on-base/accept-payments/pay-per-api-request). The pay-per-request demo currently describes Base Sepolia test USDC; production flows have distinct requirements. Check current [CDP x402 documentation](https://docs.cdp.coinbase.com/x402/welcome) before implementing.
- **Agent identity:** [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004) is an Ethereum standard proposal for agent identity/reputation registries. Verify current proposal status, Base deployment addresses, and official registration procedures before asserting a live Base deployment.
- **Wallets and smart accounts:** select an official wallet/provider implementation and confirm Base chain support, key custody, account recovery, signing model, sponsorship policy, and spending limits. For Coinbase Developer Platform Wallets, start with the [non-custodial wallet overview](https://docs.cdp.coinbase.com/wallets/non-custodial-wallets/overview) and its current [smart-account documentation](https://docs.cdp.coinbase.com/wallets/using-wallets/smart-accounts). A server-side autonomous wallet is not safe merely because it is controlled by an agent framework.
- **Coinbase Wallet MCP:** the current [Wallet MCP docs](https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/wallet-mcp) describe wallet actions; Base docs state the older Base MCP documentation moved to this Coinbase Developer Platform product. This is separate from the [Base docs MCP](https://docs.base.org/mcp), which provides documentation search. Review available tools, permissions, and transaction controls before connecting a wallet. Do not install an unofficial MCP server or pass it private keys based only on a name match.

## Official setup entry points

The AgentKit repository currently starts a Node.js template with:

```sh
npm create onchain-agent@latest
```

Follow the repository's current prerequisites and setup prompts. Never commit CDP or model API credentials.

Coinbase Wallet MCP can be added to supported clients using its official endpoint. For example:

```sh
claude mcp add --transport http wallet-mcp "https://wallet-mcp.coinbase.com/?src=cdp-docs"
codex mcp add wallet-mcp --url "https://wallet-mcp.coinbase.com/?src=cdp-docs"
```

Wallet MCP documents three distinct signing modes: per-action user approval, eligible agent wallets with spending controls, and a local self-custodial agent wallet. Review the current [mode comparison and threat model](https://docs.cdp.coinbase.com/ai-agents/coinbase-for-agents/wallet-mcp) before selecting one. A local agent wallet's key is not stored or recoverable by Coinbase; protect the local environment and only fund it with an amount acceptable to lose.

For x402, use the current [CDP buyer quickstart](https://docs.cdp.coinbase.com/x402/buyer/quickstart) or [seller quickstart](https://docs.cdp.coinbase.com/x402/seller/quickstart). Confirm supported networks, facilitator requirements, and payment limits; never retry an ambiguous payment blindly.

## Safety checklist

1. Use a dedicated wallet with a narrow balance and explicit per-transaction/per-period limits.
2. Keep signing keys outside prompts, source control, logs, and client-side bundles.
3. Separate read-only research from transaction signing and broadcasting.
4. Simulate, validate recipient/chain/token/amount, and require human approval where appropriate.
5. For x402, validate payment requirements and cap payment amounts before retrying. Do not blindly retry after ambiguous payment outcomes.
6. Follow the latest protocol, SDK, and facilitator docs; record which network (testnet or mainnet) an example uses.
