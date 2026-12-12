# Documentation index

How the docs are organised and when to update them is described in `../CLAUDE.md`
("Documentation — keep it current").

| Page | What it holds |
|---|---|
| [architecture.md](architecture.md) | System overview, components, data flow, cross-language contract |
| [roadmap.md](roadmap.md) | Phases, milestones and status |
| [open-questions.md](open-questions.md) | Decisions still pending; each one becomes an ADR |
| [threat-model.md](threat-model.md) | Assets, attackers, attack vectors and their mitigations |
| [adr/](adr/) | Architecture decision records (one decision per file) |
| [features/](features/) | One page per main feature: purpose, design, interfaces, status |
| [memoria/](memoria/) | Final technical report for the course (Spanish) |

## Architecture decision records

| # | Decision | Status |
|---|---|---|
| [0001](adr/0001-monorepo.md) | One monorepo for all components | Accepted |
| [0002](adr/0002-python-typescript-split.md) | Python for ML and orchestration, TypeScript for UserOp execution | Proposed |
| [0003](adr/0003-ai-proposes-contracts-decide.md) | The AI proposes, the contracts decide | Accepted |
| [0004](adr/0004-fork-based-testing.md) | Test on a mainnet fork, mocks for unit tests and public testnets | Accepted |
| [0005](adr/0005-train-on-underlying-history.md) | Train on underlying asset history, not token history alone | Proposed |
| [0006](adr/0006-reuse-audited-7579-account.md) | Reuse an audited ERC-7579 account; write only the modules | Accepted |

## Feature pages

| Feature | Phase | Page |
|---|---|---|
| Data pipeline and price tensor X_t | 1 | [features/data-pipeline.md](features/data-pipeline.md) |
| RL agent (EIIE, PVM, OSBL) | 2 | [features/rl-agent.md](features/rl-agent.md) |
| Smart account and guardrail hooks | 3 | [features/smart-account.md](features/smart-account.md) |
| Signer (MPC-TSS / FROST) | 3 | [features/signer.md](features/signer.md) |
| Orchestrator | 4 | [features/orchestrator.md](features/orchestrator.md) |
| Executor (UserOps, quotes, bundler) | 4 | [features/executor.md](features/executor.md) |
| x402 paid data | 4 | [features/x402.md](features/x402.md) |
| Backtesting and metrics | 5 | [features/backtesting.md](features/backtesting.md) |
| Drift monitoring | 5 | [features/monitoring.md](features/monitoring.md) |
