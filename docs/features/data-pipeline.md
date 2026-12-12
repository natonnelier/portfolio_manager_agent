# Data pipeline and price tensor X_t

- **Phase:** 1 · **Status:** designed; code to be ported (open question Q1)
- **Code:** `packages/pm_core/src/pm_core/data/`
- **Decisions:** [ADR-0005](../adr/0005-train-on-underlying-history.md)

## Purpose

Turn raw prices into the rank-3 tensor `X_t` the RL agent consumes, without
look-ahead or survivorship bias.

## Design

- **Sources** (`data/sources/`): underlying equity/ETF history (training), xStocks API
  v2 `/public/assets/{symbol}/price-data` (token prices), Ondo, x402-paid oracle data.
- **Calendar alignment** (`calendar.py`): tokens trade 24/7, underlyings do not
  (open question Q9).
- **Cleaning** (`cleaning.py`): deterministic gap filling (forward fill of the last
  close, flat high/low, decaying flag) and listing masks.
- **Tensor** (`tensor.py`): for each period t, features close/high/low over a window
  of n periods for m assets, each divided by the latest close `v_t`:
  `X_t = [V_t / v_t, V_t^hi / v_t, V_t^lo / v_t]`, shape `(3, m, n)`.
- **Storage** (`store.py`): Parquet under `data/`, one versioned dataset per build.

## Rules

- An asset enters the tensor only from `listed_at`. Before that it is masked, and its
  weight is forced to 0, never back-filled.
- Asset order follows `configs/universe.yaml` (cash first).

## Interfaces

- Input: `configs/universe.yaml`, source API credentials in `.env`.
- Output: tensor dataset consumed by `pm_core.rl` and `pm_core.backtest`.

## Open questions

Q1, Q3, Q4, Q9 in [open-questions.md](../open-questions.md).
