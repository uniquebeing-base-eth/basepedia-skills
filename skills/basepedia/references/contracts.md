# Contract database

Machine-readable records live in [`data/tokens.json`](../data/tokens.json). This is an intentionally small starter dataset, not an exhaustive token list. Its current size does not meet the 150+ target.

## Evidence states

These are deliberately distinct:

- **Officially documented**: a primary source names the address on Base.
- **On-chain presence checked**: an RPC query for Base chain ID and non-empty bytecode succeeded on the recorded date.
- **Source-code verified**: the explorer or a trusted verification service confirms published source corresponds to deployed bytecode.
- **Unverified / unknown**: one or more checks have not been established.

Do not treat one state as proof of another. The starter USDC record is documented by Circle and links to Basescan, but this repository has not independently confirmed bytecode or source-code verification. The local Base RPC and explorer requests were inaccessible during its initial research; the data therefore does not claim either verification.

## USDC on Base

Circle's official [USDC contract-address reference](https://developers.circle.com/stablecoins/usdc-contract-addresses) lists Base Mainnet USDC as:

`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`

The data file records the source, explorer URL, chain, and explicit verification caveat. Recheck Circle's source and the [Basescan token page](https://basescan.org/token/0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913) before relying on the address.

Base's [USDC network reference](https://docs.base.org/base-chain/network-information/ecosystem-bridges#usdc-on-base) distinguishes Circle's native USDC from USDbC, a legacy bridged token. Do not treat the two addresses as interchangeable. Base documentation also confirms USDC's six decimals in its [amounts guidance](https://docs.base.org/sdks/base-earn/concepts#amounts-and-slippage).

## Adding a token

Include only records with an authoritative source. Keep contract existence and source-code verification separate. Fill unknown supply or deployment information with `null`; do not infer a deploy date from a first mint. Validate records with:

```sh
python skills/basepedia/scripts/validate-contracts.py
python skills/basepedia/scripts/validate-contracts.py --check-rpc
```

The optional RPC check tests chain ID and non-empty bytecode. It cannot prove the identity, safety, ownership, or source-code verification of a contract.
