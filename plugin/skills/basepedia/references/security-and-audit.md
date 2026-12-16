# Security and audit readiness

Use this checklist before mainnet:

- Reproduce builds and pin compiler/dependency versions.
- Add unit, fork, invariant, and differential tests for all privileged state transitions.
- Review initialization, upgrade, pause, ownership, and timelock controls.
- Test cross-chain and bridge assumptions, including retries and failed-message handling.
- Verify permit, allowance, token, fee, and rounding behavior.
- Check chain ID and recipient validation in every signing path.
- Separate proxy implementation, bytecode, source verification, and deployment observations.
- Run static analysis and an independent audit for high-risk code.
- Maintain incident response, key rotation, pause, and recovery procedures.
- Confirm monitoring and alerting for privileged calls, unusual balances, failed bridges, and abnormal RPC behavior.

This package does not certify a contract or protocol as safe.
