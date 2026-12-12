# Signer — custodia MPC-TSS / FROST (Fase 3)

Prueba de concepto de custodia con firma por umbral (2 de 3) para la clave dueña de la
Smart Account. Las claves de sesión del agente **no** pasan por acá: este componente
solo firma operaciones administrativas (instalar/desinstalar módulos, rotar claves de
sesión, retirar fondos).

Decisión pendiente (ver `docs/open-questions.md` y `docs/features/signer.md`):

- **FROST (RFC 9591)** produce firmas Schnorr: requiere un validador ERC-7579 propio
  que verifique Schnorr on-chain.
- **ECDSA por umbral** (por ejemplo GG20/CGGMP) produce firmas ECDSA estándar,
  compatibles con validadores existentes.

La ejecución dentro de un TEE (enclave seguro) se documenta como diseño; la PoC corre
localmente.
