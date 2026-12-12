# Open questions

Each question blocks or shapes part of the design. When one is settled, write an ADR
and remove it from this list.

| # | Question | Blocks | Notes |
|---|---|---|---|
| Q1 | Where is the Phase 1 code and data? | data pipeline | The roadmap marks Phase 1 as done but this repo started empty. Port it into `pm_core/data/`. |
| Q2 | Which EVM chain? | executor, contracts, `universe.yaml` addresses, anvil fork | xStocks launched on Solana (not ERC-4337). Need a chain with the chosen xStocks *and* Ondo tokens, 0x Swap API support, an EntryPoint v0.7+ and a bundler. |
| Q3 | Final asset list (10–12 + USDC)? | `universe.yaml`, X_t shape | Current list is a candidate set. Check transfer restrictions / eligibility (KYC) for each token. |
| Q4 | Decision frequency: 30 min or 1 day? | data sources, training config, gas budget | 30 min matches Jiang et al. but needs intraday history and makes gas and latency (~1.82 s) matter more. |
| Q5 | Python + TS split confirmed? | executor | See [ADR-0002](adr/0002-python-typescript-split.md) (Proposed). |
| Q6 | Which ERC-7579 account and session-key module? | contracts, executor | Candidates: Nexus (Biconomy), Kernel (ZeroDev), Safe + Safe7579 (Rhinestone); Smart Sessions for session keys. See [ADR-0006](adr/0006-reuse-audited-7579-account.md). |
| Q7 | FROST (Schnorr) or threshold ECDSA for custody? | signer, contracts | FROST needs a custom Schnorr validator module. |
| Q8 | Sanctions source for the preCheck hook? | contracts | e.g. an on-chain sanctions oracle on the chosen chain, or a mock list for tests. |
| Q9 | How to treat periods when the underlying market is closed? | data pipeline | Tokens trade 24/7, underlyings do not: freeze, mask, or trade only in market hours. |
