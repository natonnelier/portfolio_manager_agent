# ADR-0004: Test on a mainnet fork; mocks for unit tests and public testnets

- **Status:** Accepted
- **Date:** 2026-12-12

## Context

Real RWA tokens (xStocks, Ondo) and the 0x Swap API do not exist on public testnets,
so a testnet-only setup cannot exercise real liquidity, decimals or transfer
restrictions.

## Decision

Three levels:

1. **Unit:** Foundry tests with `MockRWA` tokens and a mock router.
2. **Integration / demo:** an anvil fork of the target chain pinned to a block, with a
   local bundler. Real token addresses and liquidity.
3. **Public testnet:** deploy modules with mocks to meet the "deployed on testnet"
   milestone.

## Consequences

- Needs an RPC endpoint for the target chain (`RPC_URL`) and a pinned
  `FORK_BLOCK_NUMBER` for reproducibility.
- 0x quotes from the live API may not match the fork state; the fork demo may need
  routing through on-chain DEX pools directly, or a pinned block close to "now".
