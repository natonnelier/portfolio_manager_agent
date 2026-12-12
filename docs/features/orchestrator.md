# Orchestrator

- **Phase:** 4 · **Status:** not started
- **Code:** `packages/pm_core/src/pm_core/orchestrator/`
- **Decisions:** [ADR-0003](../adr/0003-ai-proposes-contracts-decide.md)

## Purpose

Run one decision period: data → model → orders → risk checks → executor → bookkeeping.

## Design

- `loop.py`: scheduler (one run per period); idempotent per period via the intent nonce.
- `planner.py`: computes the drifted weights `w'_t`, the target `w_t`, and the minimal
  set of swaps through USDC. Drops trades under `min_trade_notional_usd`.
- `risk.py`: checks the plan against `configs/risk_limits.yaml` (weight caps, minimum
  cash, turnover, per-trade notional). Rejects instead of clipping, and logs why.
- `executor_client.py`: sends `RebalanceIntent`, receives `ExecutionReport`, writes
  realised weights to the PVM.

## Interfaces

`schemas/rebalance_intent.schema.json`, `schemas/execution_report.schema.json`.
