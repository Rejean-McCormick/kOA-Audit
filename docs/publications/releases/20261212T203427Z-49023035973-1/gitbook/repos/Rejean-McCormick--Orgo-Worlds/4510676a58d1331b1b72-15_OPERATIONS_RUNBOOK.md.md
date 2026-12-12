<!-- Frozen source: https://github.com/Rejean-McCormick/Orgo-Worlds/blob/9a7f43ff26a36162ac450d0163758e9cd49004fa/docs/Technical-Reference/Worlds/15_OPERATIONS_RUNBOOK.md | commit: 9a7f43ff26a36162ac450d0163758e9cd49004fa | SHA-256: 286ffb922de38c56674428921a4c7b4e9d3c59c3602d069d2919789eee6a899b -->

# Operations runbook

## State

Back up `runtime/orgo-worlds-state.json` together with the repository/configuration.
No operational Orgo task/case/signal tables belong to this repository.

## Validation

Run `npm run validate`. The architecture check fails if main-product operational
dependencies such as Interaction Kernel, intake or work modules are reintroduced.
