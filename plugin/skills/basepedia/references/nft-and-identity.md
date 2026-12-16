# NFT, creator, and identity tooling

Use official registry documentation and verified contract implementations. A marketplace listing or metadata URL is not proof of ownership or authenticity.

## NFT checklist

- Confirm chain ID and exact collection contract.
- Validate the contract interface, royalty implementation, transfer restrictions, and operator approvals.
- Verify ownerOf/tokenURI before copying metadata.
- Distinguish token-owned assets, on-chain URI, IPFS availability, and mutable metadata.
- Pin or retain source metadata and media provenance where required.
- Bound marketplace approvals and revoke or test them explicitly.
- Simulate mint and transfer flows on Base Sepolia.

## Identity and registries

- ERC-8004 status and deployments must be rechecked from the current EIP and official registry documentation.
- Separately record registry, resolver, agent ID, reputation source, and signature verification.
- Reputation is a derived or third-party observation, not proof of safety or endorsement.
- Do not treat a social handle or directory entry as canonical identity.

Official discovery sources:

- [Base docs](https://docs.base.org/llms.txt)
- [ERC-8004 EIP](https://eips.ethereum.org/EIPS/eip-8004)
- [AI agent resources](https://docs.base.org/get-started/resources-for-ai-agents)
