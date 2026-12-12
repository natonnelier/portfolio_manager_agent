# Smart account and guardrail hooks

- **Phase:** 3 · **Status:** module skeletons (fail closed), minimal interfaces
- **Code:** `contracts/`
- **Decisions:** [ADR-0003](../adr/0003-ai-proposes-contracts-decide.md), [ADR-0006](../adr/0006-reuse-audited-7579-account.md)

## Purpose

Make the account itself enforce the risk limits, whatever the off-chain code does.

## Design

- **Account:** audited ERC-7579 account (choice pending, Q6) behind the ERC-4337
  EntryPoint.
- **Session keys:** existing session-key module; the agent's key may only call the
  allowlisted router and token contracts, with spend caps and a TTL from
  `risk_limits.yaml`.
- **`SanctionsPreCheckHook`:** decodes the execution calldata (single and batch) and
  reverts if any target or recipient is flagged by the sanctions oracle.
- **`NavGuardPostCheckHook`:** preCheck values the tracked tokens with a valuation
  oracle and returns it as hook data; postCheck revalues and reverts if the drop
  exceeds `maxNavDropBps`. Covers slippage, sandwich attacks and drains in one check.
- **ERC-7484 registry:** modules are attested and the account only installs attested
  modules.

## Status of the code

The hooks implement install/uninstall and module-type checks. `preCheck`/`postCheck`
revert with `NotImplemented` (fail closed) until Phase 3.

## Tests

See the required tests in [threat-model.md](../threat-model.md).
