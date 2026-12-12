<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/1-Overview/Components-Konnaxion-and-Malkuth.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: 72a23fc991e388f0fcfe5cb35df6b3e20cb57b5fb73c960a4d873f264c33b8ce -->

# Konnaxion and runtime application

Konnaxion owns civic/public state, deliberation, consultations, readings, DecisionRecords and related product state.

“Malkuth” remains a conceptual runtime/application role only; it is not an activation authority by itself.

## Konnaxion boundaries

- Konnaxion can own desired/application selection for knowledge or product experiences.
- It does not automatically own Runtime Pack verification or active Runtime Pack state.
- It does not acquire Orgo workflow state or Kristal epistemic authority through integration.

## kOA-Linux Runtime Pack state

In the current kOA-Linux contracts:

- `kristal_runtime` owns Runtime Pack verification/compatibility and active-state records;
- `kristal_runtime` emits activation/rollback receipts and owns runtime health;
- kOA Node Agent performs narrow privileged node-local transitions when required;
- Release Set/channel compatibility belongs to kOA-Linux platform contracts.

Runtime Pack active state is owned by `kristal_runtime`; Konnaxion does not own platform activation state.


## Katalyse — 2026-11-30 coordination supplement

Keen Konnect remains the stable collaborative core; Katalyse consumes context and returns structured proposals. [C0 return loop](../2-Technical-Reference/40-integration/katalyse/README.md).
