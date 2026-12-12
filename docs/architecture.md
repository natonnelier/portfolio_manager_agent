# Architecture

## Goal

Manage a portfolio of 10–12 tokenized real-world assets (xStocks equities/ETFs, Ondo
fixed income) plus USDC with a Deep RL agent, and execute its decisions on-chain
through an ERC-4337 / ERC-7579 smart account whose modules enforce risk limits.

## Core principle

**The AI proposes, the contracts decide** ([ADR-0003](adr/0003-ai-proposes-contracts-decide.md)).
The model's only output is a target weight vector `w_t`. Turning it into transactions
is deterministic code, checked twice: off-chain (cheap, fails fast) and on-chain
(authoritative, reverts the whole UserOperation).

## Components

```
 ┌───────────────┐   X_t    ┌──────────────┐   w_t   ┌──────────────────┐  RebalanceIntent  ┌──────────────────┐
 │ Data pipeline │ ───────▶ │ RL agent     │ ──────▶ │ Orchestrator     │ ────────────────▶ │ Executor (TS)    │
 │ (Python)      │          │ EIIE+PVM     │         │ diff → orders →  │   (HTTP/JSON)     │ quotes, UserOp   │
 └──────┬────────┘          └──────────────┘         │ off-chain risk   │ ◀──────────────── │ build, session-  │
        │ x402-paid data                             └──────────────────┘  ExecutionReport  │ key sign, bundler│
        ▼                                                     ▲                             └────────┬─────────┘
 ┌───────────────┐                                            │ fills, NAV, drift                    │ UserOp
 │ x402 client / │                                   ┌────────┴─────────┐                           ▼
 │ mock server   │                                   │ Monitoring       │                ┌─────────────────────┐
 └───────────────┘                                   │ Evidently        │                │ EntryPoint → Smart  │
                                                     └──────────────────┘                │ Account (7579)      │
                                                                                         │  ├ Session validator │
                                                                                         │  ├ preCheck: OFAC    │
                                                                                         │  └ postCheck: NAV    │
                                                                                         └─────────────────────┘
```

| Component | Code | Feature page |
|---|---|---|
| Data pipeline | `packages/pm_core/src/pm_core/data/` | [data-pipeline.md](features/data-pipeline.md) |
| RL agent | `packages/pm_core/src/pm_core/rl/` | [rl-agent.md](features/rl-agent.md) |
| Backtest | `packages/pm_core/src/pm_core/backtest/` | [backtesting.md](features/backtesting.md) |
| Orchestrator | `packages/pm_core/src/pm_core/orchestrator/` | [orchestrator.md](features/orchestrator.md) |
| Monitoring | `packages/pm_core/src/pm_core/monitoring/` | [monitoring.md](features/monitoring.md) |
| x402 client and mock | `pm_core/payments/`, `services/x402-mock/` | [x402.md](features/x402.md) |
| Executor | `executor/` | [executor.md](features/executor.md) |
| Smart account modules | `contracts/` | [smart-account.md](features/smart-account.md) |
| Signer | `signer/` | [signer.md](features/signer.md) |

## One decision period, end to end

1. The orchestrator fetches the latest prices (public APIs, or x402-paid oracle data)
   and the data pipeline appends them to the price history.
2. The data pipeline builds `X_t` (3 features × m assets × n periods, normalised by
   the latest close).
3. The RL agent reads `w_{t-1}` (from the last `ExecutionReport`, i.e. real fills)
   and outputs `w_t`.
4. The planner turns `w'_{t} → w_t` into a minimal set of swaps, dropping dust trades.
5. Off-chain risk checks run with `configs/risk_limits.yaml`. Failing intents are
   never sent.
6. The orchestrator sends a `RebalanceIntent` to the executor.
7. The executor gets quotes (0x Swap API, xStocks RFQ), builds a batched call
   (approve + swap…), wraps it in a UserOperation signed with the scoped session key,
   and submits it to a bundler.
8. On-chain: EntryPoint → smart account → session-key validator → preCheck hook
   (sanctions) → execution → postCheck hook (NAV drop / slippage). Any violation
   reverts the whole operation.
9. The executor returns an `ExecutionReport`; realised weights go back into the PVM
   and to monitoring.

## Cross-language contract

`schemas/*.schema.json` (JSON Schema 2020-12) is the only coupling between Python and
TypeScript. Both sides validate the same examples in `schemas/examples/` in their
test suites, so drift between them fails CI.

| Schema | Direction | Python | TypeScript |
|---|---|---|---|
| `rebalance_intent` | orchestrator → executor | `pm_core.schemas.RebalanceIntent` | `executor/src/schemas.ts` |
| `execution_report` | executor → orchestrator | `pm_core.schemas.ExecutionReport` | `executor/src/schemas.ts` |

## Configuration

| File | Used by |
|---|---|
| `configs/universe.yaml` | data pipeline, RL agent (asset order = weight order), executor (addresses) |
| `configs/risk_limits.yaml` | orchestrator risk checks, contract deploy scripts (hook params) |
| `configs/training/*.yaml` | RL trainer |
| `.env` | secrets and endpoints (see `.env.example`) |

## Environments

See [ADR-0004](adr/0004-fork-based-testing.md).

| Level | Chain | Tokens | Used for |
|---|---|---|---|
| Unit | Foundry / in-memory | `MockRWA` | contract and module tests |
| Integration / demo | anvil fork of the target chain | real RWA tokens, real liquidity | end-to-end runs (Phase 4 milestone) |
| Public testnet | e.g. Sepolia | `MockRWA` + mock router | "deployed on testnet" milestone |
