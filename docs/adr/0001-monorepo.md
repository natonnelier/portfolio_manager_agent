# ADR-0001: One monorepo for all components

- **Status:** Accepted
- **Date:** 2026-12-12

## Context

The system has Python (data, RL, orchestration), TypeScript (UserOp execution) and
Solidity (account modules) parts, a signer PoC and a mock service. They share risk
limits and a message format. One person builds it in 12 weeks for one course report.

## Decision

Keep everything in one git repository, one top-level folder per component, each with
its own toolchain. Components never import each other's code; they connect only
through `schemas/`, `configs/` and contract ABIs.

## Alternatives considered

- One repo per component — needs versioning and publishing of shared schemas and
  limits, and the end-to-end test would span several repos. No benefit at this size.

## Consequences

- Schema or risk-limit changes land atomically in one commit, checked by CI.
- One docker-compose stack and one CI pipeline (with path filters per component).
- A component can still be split later (`git filter-repo`) if, for example, the
  contracts get audited or the signer becomes real custody code.
