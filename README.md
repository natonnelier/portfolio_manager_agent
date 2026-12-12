# Portfolio Manager Autónomo de Activos Tokenizados (RWA)

Sistema autónomo de gestión de portafolios para activos del mundo real tokenizados
(RWA), que combina **Deep Reinforcement Learning** (EIIE + PVM + OSBL) con una
infraestructura de ejecución on-chain basada en **Smart Accounts modulares**
(ERC-4337 / ERC-7579).

Proyecto final de la asignatura **IA Aplicada a FinTech** — Nicolás Tonnelier.

## Idea central

> La IA propone, los contratos deciden.

El agente de RL produce un vector de ponderaciones objetivo. A partir de ahí todo es
determinista: el orquestador calcula las órdenes, aplica controles de riesgo
off-chain y envía una intención al ejecutor, que construye una `UserOperation`. La
Smart Account la valida con claves de sesión acotadas y la filtra con hooks
`preCheck` (sanciones/OFAC) y `postCheck` (deslizamiento y caída de patrimonio),
que revierten la operación si se violan los límites.

```
Datos ──▶ Agente RL ──▶ Orquestador ──▶ Ejecutor (TS) ──▶ EntryPoint ──▶ Smart Account + Hooks
```

## Estructura del repositorio

| Carpeta | Contenido |
|---|---|
| `packages/pm_core/` | Núcleo en Python: datos, agente RL, backtesting, orquestador, monitoreo |
| `executor/` | Servicio TypeScript: cotizaciones, armado de UserOps, envío al bundler |
| `contracts/` | Módulos ERC-7579 en Solidity (hooks, validadores) y mocks |
| `signer/` | Prueba de concepto de custodia MPC-TSS / FROST |
| `services/x402-mock/` | API de precios protegida con HTTP 402 (x402) para demos |
| `schemas/` | Esquemas JSON compartidos entre Python y TypeScript |
| `configs/` | Universo de activos, límites de riesgo, configuración de entrenamiento |
| `docs/` | Arquitectura, decisiones (ADR), documentación por funcionalidad, memoria técnica |

## Requisitos

- [uv](https://docs.astral.sh/uv/) (Python 3.12)
- Node.js ≥ 20
- [Foundry](https://book.getfoundry.sh/) (para `contracts/`)
- Docker (para el stack local)

## Primeros pasos

```bash
cp .env.example .env   # completar las variables necesarias
make setup             # instala dependencias de Python, TypeScript y Solidity
make test              # corre todas las suites de tests
make up                # levanta anvil (fork), el mock x402 y el ejecutor
```

## Hoja de ruta

| Fase | Semanas | Objetivo | Estado |
|---|---|---|---|
| 1. Arquitectura, ingesta de datos y selección RWA | 1–3 | Tensor de precios `X_t` validado | Completado |
| 2. Motor de IA (EIIE, PVM, OSBL) | 4–6 | Agente que supera Buy & Hold, UCRP y Best Stock | En curso |
| 3. Smart Accounts y guardarraíles | 7–8 | Módulos ERC-7579 desplegados y testeados | Pendiente |
| 4. Integración DeFi, intents y x402 | 9–10 | Prueba end-to-end on-chain iniciada por la IA | Pendiente |
| 5. Backtesting, MLOps y memoria | 11–12 | Reporte cuantitativo, monitoreo de drift, memoria técnica | Pendiente |

El detalle está en [`docs/roadmap.md`](docs/roadmap.md) y las decisiones de diseño en
[`docs/adr/`](docs/adr/).

## Aviso

Proyecto académico. No constituye asesoramiento financiero ni está pensado para
operar con fondos reales.
