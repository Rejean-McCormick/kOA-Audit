<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal/wiki/Protocols-and-Clinical-Logic | commit: ce7bf859c2d59e5b7b4302e741120a305d415d60 | SHA-256: 6362a573102a3f7bcc77c6f648901526be252431a9cdaf01c2427bf02526819b -->

# Protocols and Clinical Logic

MediKristal separates **medical knowledge** from **rules that act on patient context**.

## Why protocols are separate

A medical source may establish that a condition is associated with a symptom. A protocol establishes what should happen under defined conditions.

```text
knowledge assertion
≠ protocol rule
```

## Conceptual rule

```json
{
  "protocol_id": "protocol:adult_pneumonia_initial_assessment",
  "version": "1.0",
  "applies_to": {
    "age_min": 18,
    "jurisdiction": "CA-QC"
  },
  "trigger": {
    "all": [
      {"symptom": "symptom:fever"},
      {"symptom": "symptom:cough"}
    ]
  },
  "then": [
    {"consider_test": "test:oxygen_saturation"},
    {"consider_test": "test:chest_xray"}
  ],
  "provenance_refs": ["source:guideline-example"],
  "status": "under_review"
}
```

## Deterministic does not mean simplistic

MediKristal favors explicit and auditable execution. That can include deterministic rules, thresholds, decision trees, contraindication checks, and validated scoring systems.

Probabilistic medical information can still be represented, but it should remain explicit:

```text
model identity
version
inputs
calibration / evidence
output meaning
applicability
policy governing use
```

The goal is not to ban probability. It is to prevent hidden authority.

## Future standards

MediKristal can begin with simple JSON rules, then move toward standard computable representations:

- [Clinical Quality Language (CQL)](https://cql.hl7.org/)
- [FHIR Clinical Reasoning](https://hl7.org/fhir/clinicalreasoning-module.html)
- `PlanDefinition`
- `ActivityDefinition`
- `Library`
- `ValueSet`

## Required explanation

A protocol output should expose:

```text
which rule fired
which patient facts matched
which assertions were used
which source versions supported them
which warnings or exclusions applied
which Runtime Pack produced the result
```

## Safety boundary

MediKristal can support clinical reasoning without collapsing the distinction between information and professional decision.

```text
validated information / protocol output
≠ automated final clinical decision
```

## What the 2.2 episode runs

The [unified episode](Unified-Episode-Demo) applies a versioned fictitious procedure to answers collected in that episode. It compares available simulated exams, records authorization, reevaluates after an admitted result, and exposes corrections for a decision review. A completed task does not supply a result. See [the exchange boundary](Orgo-and-Result-Return). Real protocols still require admission for their intended scope.
