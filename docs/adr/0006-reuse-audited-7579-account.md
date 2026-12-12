# ADR-0006: Reuse an audited ERC-7579 account; write only the modules

- **Status:** Accepted (choice of account pending — see open question Q6)
- **Date:** 2026-12-12

## Context

Writing a smart account is security-critical and out of scope. Several audited
ERC-7579 accounts and session-key modules exist.

## Decision

Use an existing audited ERC-7579 account (candidates: Nexus, Kernel, Safe + Safe7579)
and an existing session-key module (e.g. Smart Sessions). Our own Solidity is limited
to the guardrail hooks (sanctions preCheck, NAV postCheck) and, if FROST is chosen,
a Schnorr validator.

## Consequences

- `contracts/src/interfaces/IERC7579Module.sol` is a temporary minimal copy of the
  interfaces; replace it with the chosen kit's interfaces once Q6 is settled.
- Module tests should run against the real account implementation, not only in
  isolation.
