<!-- Frozen source: https://github.com/Rejean-McCormick/Orgo-Worlds/blob/9a7f43ff26a36162ac450d0163758e9cd49004fa/docs/Technical-Reference/Worlds/09_INFRASTRUCTURE_SCOPING.md | commit: 9a7f43ff26a36162ac450d0163758e9cd49004fa | SHA-256: 444e0e804e103472a69687eb743df2e929143aa862a3c4044980cbbea1efdbb9 -->

# Infrastructure scoping

The standalone repository is intentionally lightweight. Its runtime state is
`runtime/orgo-worlds-state.json` unless a future explicit control-plane storage
backend replaces it. It does not require the main Orgo PostgreSQL/Prisma schema,
worker, outbox or provider adapters.

Main Orgo infrastructure remains owned and operated by the `Orgo` repository.
