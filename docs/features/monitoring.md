# Drift monitoring

- **Phase:** 5 · **Status:** not started
- **Code:** `packages/pm_core/src/pm_core/monitoring/`

## Purpose

Detect model degradation before it costs money: data drift (input distribution) and
concept drift (the input → good allocation relation changes).

## Design

- Reference window: the training set's feature distribution.
- Data drift: Evidently reports on the per-asset normalised features of `X_t`, run
  each period on a rolling window.
- Concept drift: rolling realised log return vs. benchmarks; rolling tracking error
  between token and underlying (ADR-0005).
- Alibi Detect as an alternative for online detectors.
- Action on alert: log and flag; optionally switch the orchestrator to a conservative
  mode (hold or move to cash). The on-chain hooks stay the final safety net.
