# Basepedia upstream watch runbook

## One run

1. Create a clean branch.
2. Run source and contract validation.
3. Refresh only read-only public snapshots.
4. Compare live results with cached records.
5. Update mechanical values and timestamps only.
6. Mark blocked sources explicitly.
7. Open one PR containing the diff and test output.

Generate the bounded report before opening a PR:

```sh
python skills/basepedia-watch/watch.py \
  --json /tmp/basepedia-watch.json \
  --markdown /tmp/basepedia-watch.md \
  --pr-body /tmp/basepedia-watch-pr.md
```

The generated PR body is reviewable and explicitly excludes contract-address or chain-parameter edits.

## Mechanical updates

Allowed without separate review only when the source is unambiguous:

- Snapshot/retrieval timestamps
- Pagination normalization
- Static HTTPS link corrections
- Status text with a dated official source
- New TVL or market observations with their source and derived label

## Human review

Require review for:

- Any contract address or chain ID
- Source verification or bytecode changes
- Proxy or implementation changes
- Grant eligibility, deadline, or funding amount changes
- Legal or jurisdiction restrictions
- Network migration or sequencer/RPC changes
- Security-sensitive SDK or wallet permission changes

## Blocked sources

Preserve the last good snapshot, add a blocked status and timestamp, and do not remove or replace cached facts automatically.
