# Official Base and Coinbase source registry

The machine-readable registry is [`data/official-sources.json`](../data/official-sources.json).
It records the starting official collection, authentication mode, cache interval, pagination,
retrieval date, status, and source caveat.

## Starting authorities

- Base documentation: <https://docs.base.org/llms.txt>
- Base network and builder guidance: <https://docs.base.org/get-started/connect-to-base>
- Base website and ecosystem: <https://www.base.org>
- Base builders and funding: <https://www.base.org/builders>
- Base protocol specifications: <https://specs.base.org>
- Base GitHub organization: <https://github.com/base>
- Official Base skills: <https://github.com/base/skills>
- Official contracts: <https://github.com/base/contracts>
- Deployment records: <https://github.com/base/contract-deployments>
- Official Base demos: <https://github.com/base/demos>
- CDP documentation index: <https://docs.cdp.coinbase.com/llms.txt>
- CDP x402 documentation: <https://docs.cdp.coinbase.com/x402/welcome.md>
- Coinbase Wallet MCP: <https://docs.cdp.coinbase.com/coinbase-for-agents/wallet-mcp/skill.md>

## Crawl safely

```sh
python skills/basepedia/scripts/crawl-official-sources.py --limit 40 \
  --json /tmp/basepedia-official-sources.json
```

The crawler is read-only. It does not add a URL to the registry merely because it appears in
an index. It reports HTTP and GitHub resolution failures, and it preserves a source's
human-review state.

## Known resolution states

- `https://github.com/base/docs` returned 404 during the initial check and is not represented
  as a verified repository.
- `https://docs.cdp.coinbase.com/agent-kit/docs/welcome` returned 404 during the initial
  check. Resolve current AgentKit material from the official CDP llms.txt or search endpoint.
- Official Base or Coinbase status does not imply that a third-party directory entry,
  protocol integration, or agent plugin is endorsed or safe.
