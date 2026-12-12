# ADR-0003: The AI proposes, the contracts decide

- **Status:** Accepted
- **Date:** 2026-12-12

## Context

A DRL model can output harmful allocations: bugs, concept drift during extreme
volatility, manipulated inputs. The roadmap's main mitigation for this risk is an
unconditional postCheck hook.

## Decision

- The model's only output is a target weight vector.
- Everything from weights to transactions is deterministic, reviewable code.
- Risk limits are enforced twice from one source (`configs/risk_limits.yaml`):
  off-chain before sending, and on-chain by ERC-7579 hooks that revert the whole
  UserOperation.
- The agent signs only with a scoped, expiring session key; the owner key is never
  available to it.

## Consequences

- Off-chain checks save gas and give clear rejection reasons; on-chain checks are the
  authority.
- A test must keep the off-chain limits and the deployed hook parameters in sync.
- Hooks fail closed: a hook that cannot evaluate an operation reverts it.
