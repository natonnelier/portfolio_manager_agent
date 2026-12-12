# ADR-0002: Python for ML and orchestration, TypeScript for UserOp execution

- **Status:** Proposed
- **Date:** 2026-12-12

## Context

Data and RL work belongs in Python (PyTorch, pandas). Building ERC-4337 UserOperations
for an ERC-7579 account, managing session keys and talking to bundlers and paymasters
is far better supported in TypeScript (viem, permissionless.js, Rhinestone module-sdk)
than in Python.

## Decision

Python for everything up to the `RebalanceIntent`; a thin TypeScript executor service
for everything after it. They talk over HTTP/JSON with the JSON Schemas in `schemas/`.

## Alternatives considered

- All Python with web3.py — UserOp hashing, packing, paymaster and session-key
  encoding would be hand-written and is easy to get subtly wrong.
- All TypeScript — loses the PyTorch ecosystem for the RL agent.

## Consequences

- Two toolchains in CI; the schema tests on both sides guard the boundary.
- The session key lives only in the executor process, which narrows its exposure.
