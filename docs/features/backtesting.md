# Backtesting and metrics

- **Phase:** 5 (metrics used from Phase 2) · **Status:** metrics implemented
- **Code:** `packages/pm_core/src/pm_core/backtest/`

## Purpose

Compare the agent with benchmarks under realistic costs and latency.

## Design

- **Metrics** (`metrics.py`, implemented): fAPV (`p_T / p_0`), Sharpe ratio on
  per-period returns (optionally annualised), maximum drawdown.
- **Engine** (`engine.py`, planned): walk-forward over the test period, using the same
  planner and risk code as live (CLAUDE.md invariant 4). The executor is replaced by a
  simulator that applies commission, slippage, gas and a decision latency of ~1.82 s
  (the price used for execution is the one at `t + latency`).
- Reports state which price series was used (underlying or token; ADR-0005).
