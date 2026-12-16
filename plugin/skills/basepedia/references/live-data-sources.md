# Live data sources

Use primary sources to refresh facts that may change. Record retrieval/check dates in any snapshot and explain source limitations.

| Subject | Primary source | Authentication | Limits and pagination | Failure behavior | Cache | Authority |
|---|---|---|---|---|---|---|
| Base documentation | [llms.txt](https://docs.base.org/llms.txt), [docs MCP](https://docs.base.org/mcp) | None for llms.txt; MCP may require client setup | Paginate MCP/file results when exposed | State blocked/unavailable; do not infer docs drift | 24h, or immediately for security-sensitive pages | Authoritative Base documentation |
| Official ecosystem | [Base ecosystem](https://www.base.org/ecosystem) | None | Directory UI/API pagination varies; preserve source URL and listing date | Mark discovery unavailable, not missing | 24h | Base-directory observation, not endorsement |
| DefiLlama | [protocols](https://api.llama.fi/protocols), [chain](https://api.llama.fi/v2/chains) | None for documented public endpoints | Paginated only if endpoint requires it; otherwise normalize complete JSON | Mark unavailable/third-party on network or schema failure | 6h for TVL; 24h for metadata | Third-party derived market observation |
| Public RPC | [Base network guide](https://docs.base.org/get-started/connect-to-base), [mainnet RPC](https://mainnet.base.org), [Sepolia RPC](https://sepolia.base.org) | None for public endpoints | Provider-specific; public RPCs may throttle | Treat RPC absence separately from source verification; retry no more than once | 5m for chain ID; 1h for bytecode | On-chain observation |
| Basescan | [API](https://docs.basescan.org/) | Public key/API key policy depends on endpoint and account | Explorer-specific pagination and rate plan | Never infer verification from an endpoint outage | 24h for source verification | Explorer observation |
| Blockscout | [Base API](https://base.blockscout.com/api) | Documented public endpoint; account/key policy may vary | Paginated list endpoints | Report HTTP/schema failure explicitly | 24h for verification metadata; 5m for recent transactions | Third-party/operated explorer observation |
| Coinbase/CDP public APIs | [CDP docs](https://docs.cdp.coinbase.com/) | Public documentation; privileged APIs require credentials | Endpoint-specific; follow documented cursors | Never store or log credentials | 24h or endpoint-specific | Authoritative Coinbase API result |
| Governance | [Base governance](https://www.base.org/) | None for public discovery; governance UI/API may vary | Follow on-chain pagination | Mark status unconfirmed if inaccessible | 1h for active proposals, 24h for finalized | On-chain or official program result |
| Funding | [Builders](https://docs.base.org/get-started/builders), [Batches](https://docs.base.org/get-started/base-batches), [Ecosystem Fund](https://docs.base.org/get-started/base-ecosystem-fund) | None | No API assumed; verify deadlines manually | Mark status unconfirmed | 24h | Official program claims |
| Status and announcements | [status](https://status.base.org/), [Base blog](https://base.mirror.xyz/) | None | Use feed/event pagination where offered | State unknown status; do not infer degraded/healthy | 5m status; 24h or event publication | Authoritative service status / official announcement |
| NFT, identity, registries | Official project contract/API docs only | Product-specific | Contract logs or API cursors | Mark unknown; do not trust an unofficial aggregation | 1h for live state; 24h for registry metadata | Official project result or on-chain observation |
| Tokenized stocks | [Coinbase API](https://api.coinbase.com/v1/tokenized-stocks), [docs](https://docs.base.org/sdks/tokenized-stocks/overview) | Public read-only endpoint | `page_size` and `page_token`; validate repeated tokens | Preserve last good snapshot and mark stale | 24h | Official issuer API listing, not proof of verification or eligibility |

## Evidence and freshness rules

For every retrieval record the date and UTC timestamp, source URL, auth mode, cache interval, authority class, and failure state. Keep the distinctions:

- **authoritative**: official protocol/operator/issuer documentation or API
- **on-chain**: RPC or node observation
- **derived**: calculated or normalized from source data
- **third-party**: directory, indexer, TVL provider, or community observation
- **unknown**: unavailable or not checked

Never describe a directory or API entry as an endorsement. Directory inclusion is an observation only.

## Example read-only queries

```sh
# Base documentation index
curl -fsSL https://docs.base.org/llms.txt

# DefiLlama chain and protocol directories
curl -fsSL https://api.llama.fi/v2/chains | head -c 200
curl -fsSL https://api.llama.fi/protocols | head -c 200

# Public RPC chain identity
curl -fsSL https://mainnet.base.org \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"eth_chainId","params":[]}'

# Contract bytecode presence
curl -fsSL https://mainnet.base.org \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913","latest"]}'

# Official Coinbase tokenized-stock API with normalization parameters
curl -fsSL 'https://api.coinbase.com/v1/tokenized-stocks?page_size=500'

# Blockscout API
curl -fsSL 'https://base.blockscout.com/api/v2/addresses/0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'
```

Explorer source verification is checked separately from RPC bytecode presence. Public RPCs are not a verification oracle and are not suitable for all production workloads.

An API response or project directory is not a substitute for the underlying contract, legal terms, or source-code verification. If a primary source is unavailable, state that rather than filling the gap with an unsourced claim.
