<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal/wiki/Related-Systems-and-Links | commit: ce7bf859c2d59e5b7b4302e741120a305d415d60 | SHA-256: 2faf5c0c1b486695f0731982fe0f6a33cc4b897ceb0d07fa9f323362a3ed08d0 -->

# Related Systems and Links

MediKristal sits inside a larger knowledge-to-action ecosystem. The systems below have different responsibilities and should remain distinguishable.

## Core ecosystem

| System | Role relative to MediKristal | Links |
|---|---|---|
| **MediKristal** | medical knowledge domain, source orchestration, medical graph, protocols | [Repository](https://github.com/Rejean-McCormick/MediKristal) |
| **Kristal Framework** | portable, verifiable, status-aware knowledge artifacts | [Repository](https://github.com/Rejean-McCormick/kristal-framework) · [kOA-Linux Kristal page](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Kristal) |
| **kOA-Linux** | sovereign local runtime, verification, activation, offline continuity, policy, recovery, controlled publication | [Repository](https://github.com/Rejean-McCormick/kOA-Linux) · [Wiki](https://github.com/Rejean-McCormick/kOA-Linux/wiki) |
| **SenTient** | optional extraction/reconciliation of candidate knowledge | [Repository](https://github.com/Rejean-McCormick/SenTient) |
| **SemantiK Architect** | deterministic multilingual realization | [Repository](https://github.com/Rejean-McCormick/SemantiK_Architect) · [Wiki](https://github.com/Rejean-McCormick/SemantiK_Architect/wiki) |
| **Konnaxion** | learning, public collaboration, governance, collective-intelligence surfaces including Smart Vote | [Repository](https://github.com/Rejean-McCormick/Konnaxion) · [Wiki](https://github.com/Rejean-McCormick/Konnaxion/wiki) |
| **Orgo** | accountable operational execution, cases/tasks/routing/closure | [Repository](https://github.com/Rejean-McCormick/Orgo) · [Wiki](https://github.com/Rejean-McCormick/Orgo/wiki) |
| **UCKK** | external online learning/publication environment and Mediatheque | [UCKK](https://uckk.org) · [kOA-Linux UCKK page](https://github.com/Rejean-McCormick/kOA-Linux/wiki/UCKK) |

## Particularly relevant kOA-Linux wiki pages

- [Home](https://github.com/Rejean-McCormick/kOA-Linux/wiki)
- [Knowledge-to-Action Loop](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Knowledge-to-Action-Loop)
- [Kristal](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Kristal)
- [Portable Knowledge with Kristal](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Portable-Knowledge-with-Kristal)
- [Multilingual Knowledge Networks](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Multilingual-Knowledge-Networks)
- [Multilingual Operation](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Multilingual-Operation)
- [UCKK](https://github.com/Rejean-McCormick/kOA-Linux/wiki/UCKK)
- [kOA and UCKK Mediatheques](https://github.com/Rejean-McCormick/kOA-Linux/wiki/UCKK-Mediatheque)
- [Global Communications and Distribution](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Global-Communications-and-Distribution)
- [Release and Artifact Lifecycle](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Release-and-Artifact-Lifecycle)
- [Conformance and Validation](https://github.com/Rejean-McCormick/kOA-Linux/wiki/Conformance-and-Validation)
- [AI without Automatic Authority](https://github.com/Rejean-McCormick/kOA-Linux/wiki/AI-without-Automatic-Authority)

## Medical source links

- [SNOMED International](https://www.snomed.org/)
- [SNOMED CT CA — Canada Health Infoway](https://infocentral.infoway-inforoute.ca/en/standards/canadian/snomed-ct)
- [WHO ICD-11](https://icd.who.int/)
- [LOINC](https://loinc.org/)
- [Canada Health Infoway Terminology](https://infocentral.infoway-inforoute.ca/en/standards/canadian/terminology)
- [Health Canada Drug Product Database](https://health-products.canada.ca/dpd-bdpp/index-eng.jsp)
- [RxNorm](https://www.nlm.nih.gov/research/umls/rxnorm/)
- [WHO Guidelines](https://www.who.int/publications/who-guidelines)
- [NICE Guidance](https://www.nice.org.uk/guidance)
- [CDC](https://www.cdc.gov/)
- [Clinical Quality Language](https://cql.hl7.org/)
- [FHIR Clinical Reasoning](https://hl7.org/fhir/clinicalreasoning-module.html)

## Boundary rule

A link between systems does not imply a shared database or shared authority.

```text
integration ≠ authority merge
```

MediKristal should preserve this boundary explicitly.

## Episode workflow boundaries

See [Orgo and result return](Orgo-and-Result-Return) for which system owns task state, clinical results and episode decisions.
