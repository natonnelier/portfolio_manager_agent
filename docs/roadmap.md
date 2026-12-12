# Roadmap

Source: *Hoja de ruta del proyecto* (plan_de_trabajo_portfolio_manager_rwa, November 2026).
Update the status column as work progresses.

| Phase | Weeks | Goal | Closing milestone | Status |
|---|---|---|---|---|
| 0. Repo scaffold | — | Monorepo, toolchains, CI, schemas, configs, docs | All test suites run in CI | Done |
| 1. Architecture, data ingestion, RWA selection | 1–3 | Asset universe (10–12 xStocks/Ondo + USDC); price tensor `X_t`; missing-data and late-listing handling | `X_t` validated and ready for RL training | Done in the plan; code not yet in this repo |
| 2. AI engine (EIIE, PVM, OSBL) | 4–6 | EIIE (CNN / bRNN / LSTM) in PyTorch, PVM with c = 0.25%, OSBL training on average log return | EIIE-CNN beats Buy & Hold, UCRP and Best Stock in simulation | In progress |
| 3. Smart account and guardrails | 7–8 | ERC-4337/7579 account, session keys, preCheck (OFAC) and postCheck (slippage, sandwich) hooks, ERC-7484 attestation, MPC-TSS/FROST custody | Modules deployed on testnet, tested against liquidity-drain vectors | Pending |
| 4. DeFi integration, intents, x402 | 9–10 | xStocks API v2, 0x Swap API, intents → UserOperations → bundler → EntryPoint, x402 micropayments for oracle data | Atomic end-to-end on-chain run started by the AI and filtered by the hooks | Pending |
| 5. Backtesting, MLOps, report | 11–12 | fAPV, Sharpe, MDD with ~1.82 s decision latency and costs; drift monitoring (Evidently / Alibi Detect); final report with CNV RG 994/2024, BCRA and KYA framing | Report and live demo for the course | Pending |

## Critical dependencies (from the plan)

- Phase 2 quality depends on a gap-free `X_t` from Phase 1.
- Phase 4 needs a configured EntryPoint and paymaster on the test chain.
- Atomic RWA swaps need liquidity in xStocks vaults and 0x aggregators.

## Risks and mitigations (from the plan)

| Risk | Mitigation | Where |
|---|---|---|
| Model errors or concept drift in extreme volatility | Unconditional postCheck hook reverts if fiduciary limits are breached | [smart-account.md](features/smart-account.md), [monitoring.md](features/monitoring.md) |
| Gas and slippage friction | PVM penalises over-trading; RFQ quotes via xStocks API v2 | [rl-agent.md](features/rl-agent.md), [executor.md](features/executor.md) |
| Custody regulation in Argentina | Pure self-custody (user's smart account), avoiding PSAV category 4 registration (CNV RG 994/2024) | [signer.md](features/signer.md), memoria |
