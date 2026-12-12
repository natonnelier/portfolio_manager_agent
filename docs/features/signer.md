# Signer (MPC-TSS / FROST custody)

- **Phase:** 3 · **Status:** not started; decision pending (Q7)
- **Code:** `signer/`

## Purpose

Hold the smart account's owner key as threshold shares (2-of-3) so no single machine
can sign administrative operations: installing or removing modules, rotating session
keys, withdrawing funds.

## Options

| Option | Signature | On-chain verification | Notes |
|---|---|---|---|
| FROST (RFC 9591) | Schnorr | custom ERC-7579 validator | Named in the roadmap; simpler protocol, 2 rounds |
| Threshold ECDSA (e.g. CGGMP) | ECDSA | any standard ECDSA validator | More complex protocol, no custom contract |

## Scope for the course

A local proof of concept. TEE execution is documented as the production design, not
built. Self-custody (the user owns the account) is what keeps the system outside PSAV
registration under CNV RG 994/2024 (to be argued in the report).
