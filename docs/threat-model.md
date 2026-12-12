# Threat model

Living document: update it with every change to contracts, signer, executor or
session-key handling.

## Assets to protect

- Funds held by the smart account (USDC and RWA tokens).
- The owner key (threshold-shared by the signer).
- The agent's session key (hot, held by the executor).
- Model integrity (training data, checkpoints).

## Trust boundaries

1. Model → orchestrator: model output is untrusted input (it can be wrong).
2. Orchestrator → executor: HTTP on a private network, validated against the schema.
3. Executor → bundler / EntryPoint: public mempool exposure.
4. External data (price APIs, x402 oracles, 0x quotes): untrusted.

## Threats and mitigations

| Threat | Mitigation | Status |
|---|---|---|
| Model outputs a harmful allocation (bug, drift, adversarial data) | Off-chain risk checks + on-chain NAV postCheck hook | Hooks are skeletons (fail closed) |
| Session key leaked from the executor | Scoped session: allowed targets/selectors, spend caps, TTL, rate limit; owner can revoke | Pending (Phase 3) |
| Sandwich / MEV on swaps | Slippage limits in quotes + postCheck NAV guard; private mempool if available | Pending |
| Swap to a sanctioned or malicious address | Sanctions preCheck hook; token and router allowlists | Hook skeleton |
| Malicious or buggy module installed | Only modules attested in the ERC-7484 registry; owner-only installs | Pending |
| Drain via unlimited approvals | Exact-amount approvals inside the same batch; postCheck verifies residual allowances | Pending |
| Manipulated price data | Multiple sources; sanity bounds vs. last price; NAV valued with an oracle, not with quotes | Pending |
| Owner key compromise | Threshold signing (2-of-3), keys never assembled | Pending (signer PoC) |

## Required tests (Phase 3 milestone)

- Fuzz and invariant tests: NAV never drops beyond `max_nav_drop_bps` in one UserOp.
- Scenario tests: drain attempts through approve/transferFrom, swaps to non-allowlisted
  routers, session key used after expiry, sandwiched swap.
