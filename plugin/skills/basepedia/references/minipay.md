# MiniPay (cross-ecosystem reference)

**MiniPay is Celo-specific, not a native Base wallet or Base infrastructure.** The official [MiniPay developer docs](https://docs.minipay.xyz/) describe Mini Apps running inside MiniPay with Celo support. The [Celopedia skill](https://github.com/celo-org/celopedia-skills) provides additional Celo ecosystem references.

The official docs include a [quick start](https://docs.minipay.xyz/getting-started/quick-start.html), [manual project setup](https://docs.minipay.xyz/getting-started/project-setup.html), [wallet connection](https://docs.minipay.xyz/getting-started/wallet-connection.html), [send transaction](https://docs.minipay.xyz/technical-references/send-transaction.html), [transaction status](https://docs.minipay.xyz/technical-references/transaction-status.html), [chain switching](https://docs.minipay.xyz/technical-references/chain-switching.html), and [testing in MiniPay](https://docs.minipay.xyz/getting-started/test-in-minipay.html) references. These patterns are for MiniPay's Celo environment.

MiniPay wallet detection, Celo chain configuration, Celo contracts, fee behavior, and Mini App submission requirements must not be copied into a Base integration as if they were Base features. A project may choose to support both ecosystems, but then document and test each chain separately, including wallet behavior, RPC, chain ID, assets, and deployment addresses.

Use Base documentation for Base applications and MiniPay's official docs for MiniPay-specific behavior. This reference is included to make the cross-ecosystem boundary explicit, not to claim a Base/MiniPay integration.
