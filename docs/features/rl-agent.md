# RL agent (EIIE, PVM, OSBL)

- **Phase:** 2 · **Status:** in progress (PVM and mu_t implemented)
- **Code:** `packages/pm_core/src/pm_core/rl/` · **Config:** `configs/training/`
- **Reference:** Jiang, Xu & Liang (2017), *A Deep Reinforcement Learning Framework for
  the Financial Portfolio Management Problem*.

## Purpose

Learn a policy `(X_t, w_{t-1}) → w_t` that maximises the average logarithmic
cumulative return net of transaction costs.

## Design

- **EIIE** (`models/`): the same small network is applied to every asset
  independently (shared weights), producing one score per asset; a cash bias is added
  and a softmax yields `w_t`. Topologies: CNN (baseline), LSTM, bidirectional RNN.
  `w_{t-1}` is fed into the last layer so the policy knows the current holdings.
- **PVM** (`pvm.py`): stores `w_t` per period so mini-batches can be trained in
  parallel. Starts all-cash.
- **Transaction costs** (`pvm.py::transaction_remainder`): `mu_t` from the fixed-point
  iteration of the paper with c = 0.25%. This is how over-trading is penalised.
- **Reward**: `r_t = ln(mu_t · y_t · w_{t-1})`; the loss is the negative mean over the
  batch.
- **OSBL** (`osbl.py`): mini-batches of consecutive periods, start sampled from a
  geometric distribution biased to recent data (`geometric_bias`), plus online
  updates as new periods arrive.
- **Benchmarks** (`benchmarks.py`): Buy & Hold, UCRP, Best Stock.

## Milestone

EIIE-CNN beats all three benchmarks on fAPV in the held-out simulation period.

## Interfaces

- Input: `X_t` dataset, training config YAML.
- Output: versioned checkpoint (`model_version` is copied into every `RebalanceIntent`).
