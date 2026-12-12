<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal/wiki/What-MediKristal-Is | commit: ce7bf859c2d59e5b7b4302e741120a305d415d60 | SHA-256: 3dc96f067c2532cdb9224fab3d050cd4e77106e6813ca1ac32abaaae1a695102 -->

# What MediKristal Is

## Short definition

**MediKristal is a medical knowledge compilation and orchestration system that transforms validated medical sources into semantic, versioned, multilingual, queryable, governable Kristal artifacts.**

A useful mental model is a **living, machine-readable reference work of medicine**.

It is intended to make medical knowledge easier to:

- connect across terminology systems;
- inspect and cite;
- update without erasing history;
- review by qualified professionals;
- represent in multiple languages;
- compile into local Runtime Packs;
- query through human interfaces, APIs, or AI systems;
- distribute in authorized forms without losing provenance.

## What problem it addresses

Medicine already has large, authoritative knowledge systems. The problem is that they were built for different purposes.

```text
SNOMED CT       → clinical concepts
ICD-11          → classification
LOINC / pCLOCD  → tests and observations
CCDD / DPD      → Canadian drugs and products
RxNorm          → normalized drug interoperability
guidelines      → recommendations
local protocols → jurisdiction-specific action
```

The hard part is the **relationship between these layers**.

MediKristal therefore focuses on orchestration rather than replacement.

## What MediKristal is not

MediKristal is not:

- a chatbot;
- a large language model;
- an autonomous diagnostic engine;
- a replacement for SNOMED CT, ICD-11, LOINC, CCDD, DPD, or RxNorm;
- a single universal medical database that erases source identity;
- an automatic authority over physicians;
- a substitute for professional clinical judgment;
- a claim that uncertainty can be removed from medicine.

## Formalized knowledge, not generated knowledge

The core distinction is:

```text
AI-generated wording ≠ medical knowledge authority
```

MediKristal aims to make the medical knowledge itself explicit:

```text
Concept
Relationship
Source
Version
Jurisdiction
Applicability
Uncertainty
Review
Promotion status
Language realization
```

An AI can then consult this structure instead of reconstructing medical knowledge from unstructured prose or relying only on model memory.

## Reference work and protocol system

MediKristal has two related but distinct functions:

### 1. Medical reference

Represent what is known, by whom, under which source/version, and how concepts relate.

### 2. Clinical protocol representation

Represent explicit rules that apply medical knowledge to a defined context.

These must not be collapsed:

```text
Medical knowledge
≠ Clinical guideline
≠ Local protocol
≠ Patient data
≠ Recommendation
≠ Final clinical decision
```

## Questions MediKristal should answer

For any significant result, a mature MediKristal system should be able to answer:

- What does the system know?
- Where did this claim come from?
- Which version of the source supports it?
- Which jurisdiction and population does it apply to?
- Is it working, disputed, promoted, superseded, or revoked?
- Who was eligible to review it?
- Which review and Smart Vote reading contributed to promotion?
- Which rule produced the result?
- Which language artifact rendered the explanation?
- Can the historical result be reproduced?

That audit trail is part of the knowledge architecture, not an afterthought.

## What is available in 2.2

The [local demonstration](Unified-Episode-Demo) runs a complete synthetic episode from clickable intake to a recorded decision. The corpus and the private episode have separate ownership and access rules. See [release and Windows setup](Release-2.2-and-Windows) for the delivery scope.
