# ADR-0005: Train on underlying asset history, not token history alone

- **Status:** Proposed
- **Date:** 2026-12-12

## Context

Tokenized stocks have only months of on-chain price history, too little to train a
DRL agent. Their prices track the underlying equities/ETFs closely.

## Decision

Build the training tensor `X_t` from the underlying instruments' history (`underlying`
in `universe.yaml`). Use the token price series to measure tracking error / basis and
for the live and fork-based backtests. Assets without an underlying with long history
(e.g. Ondo yield tokens) use their own history, masked before their listing date.

## Consequences

- Backtests must state which price series they use.
- Tracking error between token and underlying becomes a monitored drift signal.
- Late-listed assets are masked, never back-filled, to avoid survivorship bias.
