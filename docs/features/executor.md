# Executor (UserOperations, quotes, bundler)

- **Phase:** 4 · **Status:** HTTP API and schema validation done; execution not started
- **Code:** `executor/`
- **Decisions:** [ADR-0002](../adr/0002-python-typescript-split.md), [ADR-0006](../adr/0006-reuse-audited-7579-account.md)

## Purpose

Turn a validated `RebalanceIntent` into one atomic UserOperation and report the result.

## API

| Method | Path | Body | Response |
|---|---|---|---|
| GET | `/health` | — | `{"status": "ok"}` |
| POST | `/intents` | `RebalanceIntent` | `ExecutionReport` (422 if invalid; 501 until execution exists) |

## Planned modules

- `account.ts`: smart account client and module installation.
- `sessionKeys.ts`: scoped session (allowed targets and selectors, spend caps, TTL).
- `quotes/zeroEx.ts`, `quotes/xstocks.ts`: 0x Swap API (`/swap/allowance-holder/quote`)
  and xStocks RFQ quotes; pick the best net of fees.
- `userop.ts`: batch `approve(exact amount) + swap` calls, gas and paymaster data,
  sign with the session key, send to the bundler, wait for the receipt, compute fills
  and realised weights.

## Rules

- Never hold the owner key. Only the session key, loaded from the environment.
- Approvals are for exact amounts, in the same batch as the swap.
