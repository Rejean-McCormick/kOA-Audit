<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK-Architect/blob/a90c3832f3afb269ad8829b597cb0b2913588d3c/README.md | commit: a90c3832f3afb269ad8829b597cb0b2913588d3c | SHA-256: bf5bb6cec88134e2ef2184a66371b4cead4663157dfd785c7b111b36e8ce45be -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](docs/MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# SemantiK Architect 1.3.0-alpha.2 — ecosystem-aligned articulation

SemantiK Architect is a deterministic semantic-to-human multilingual communication engine. The 1.3 alpha keeps the stable portable `kristal_state/6.0` articulation boundary, aligns it with Kristal/Kristall `7.0.0-draft.3.2`, and retains the first **mathematical communication profile**: MathKristal Formula IR is projected explicitly into the canonical semantic graph, planned as a mathematical articulation operation, and delegated to **Informath / MathCore / GF** for verbal realization.

## What 1.3 adds

- `MathKristalFormulaAcl` for `mathkristal.formula-ir` 1.0.0;
- full structural traceability from Formula IR nodes into the canonical semantic graph;
- `math-pure-1` and `math-natural-1` planning paths;
- `math.informalize_formula` as an additive realization operation;
- `InformathMathRealizer`, invoked through the existing `RealizerPort`;
- Formula IR → Dedukti projection and versioned Informath symbol registries;
- a candidate Euler profile and schemas/examples;
- Python SDK and CLI surfaces: `project-math` and `render-math`;
- no embedded French/English mathematical grammar and no hidden template fallback.

The profile remains **candidate-only** until a concrete Informath runtime is pinned, hashed, and passes language/profile conformance.

## Canonical pipeline

```text
external domain model / portable Kristal v6 projection / MathKristal Formula IR
        ↓ explicit ACL / communication projection
CommunicationRequest
        ↓
CommunicationPlanner
        ↓
CommunicationPlan
        ↓ lexical preflight
LanguagePlanner
        ↓
LanguagePlan / RealizationUnit
        ↓ exact lexical binding when required
RealizerPort
        ├─ generic language → versioned SA↔GF bridge → PGF/GF
        └─ mathematical language → Informath → MathCore/Informath → GF/RGL
        ↓
CommunicationResult + coverage + RuntimeSet identity
```

There is still one application pipeline. Only the realization adapter is specialized by an explicit operation/profile; no semantic or grammatical fallback is inferred at runtime.

## MathKristal integration

SemantiK Architect does not parse LaTeX to guess mathematics. It consumes a structure-first Formula IR through:

```text
semantik.mathkristal-formula-ir.communication-projection/1.0
```

The caller explicitly supplies the Formula IR and selects the expression/proposition to articulate. The ACL maps every relevant formula node to canonical graph nodes/statements, adds one explicit `present-formula` articulation anchor, and stores the original Formula IR as supporting context for the specialized realizer.

Example:

```bash
PYTHONPATH=src:. python -m semantik_architect.adapters.inbound.cli.main \
  --runtime-root runtime \
  project-math examples/mathkristal_euler_formula.json \
  --language fr --mode PURE
```

`PURE` targets the unique/verbose MathCore-style realization. `NATURAL` allows an admitted Informath runtime to request controlled variations. SemantiK never upgrades either rendering to mathematical truth.

See:

- [`docs/reference/MATHKRISTAL_FORMULA_IR_PROJECTION.md`](docs/reference/MATHKRISTAL_FORMULA_IR_PROJECTION.md)
- [`docs/reference/INFORMATH_MATH_REALIZATION.md`](docs/reference/INFORMATH_MATH_REALIZATION.md)
- [`profiles/math-pure-1/`](profiles/math-pure-1/)

## Kristal / Kristall integration

`KristalV6Acl` remains the stable portable articulation boundary: raw `kristal_state` is never interpreted as a communication request. The portable contract stays `kristal_state/6.0` / Standard `6.0.0`, while the current ecosystem design baseline is Kristal/Kristall `7.0.0-draft.3.2`.

Kristal/Kristall owns semantic identity, assertions, Mesh/axes/registries and crystallization. An upstream semantic owner or projection producer explicitly selects what is to be communicated; every selected assertion remains traceable through `source_refs`. **DaaT** (`daat`) may admit/map an external contract toward Kristal but does not decide communication obligations. **Kompiler** may assemble read-only context but cannot create truth, assertion identity or obligations.

MathKristal Formula IR can also be wrapped in the existing portable Kristal v6 communication projection when the corresponding proposition/assertion is present in an authoritative state or v7-derived v6 projection. See [`docs/reference/KRISTAL_KRISTALL_V7_ALIGNMENT.md`](docs/reference/KRISTAL_KRISTALL_V7_ALIGNMENT.md).

## Lexical and grammar authorities

The established authority split remains:

```text
Wikidata / Wikidata Lexeme → generic lexical knowledge
Domain/project terminology → explicit overrides
Informath symbol registry → formal-math ↔ GF concept bindings
GF/RGL → morphology, syntax, word order, agreement, final realization
SemantiK Architect → communication planning and articulation only
```

## Validation

```bash
PYTHONPATH=src:. python tools/validate_repository.py
```

Current snapshot validation is recorded in `VALIDATION_REPORT.md`.

## No hidden fallback

SemantiK Architect has **no hidden fallback** renderer, grammar, source parser, or semantic inference path. Missing capabilities remain explicit failures.

## Fail-closed invariant

Missing Formula IR structure, unmapped math symbols, unavailable Informath, unsupported language, invalid RuntimeSet identity, lexical gaps, or GF/Informath failures are explicit errors. SemantiK Architect does not silently substitute prose templates or change mathematical meaning.

## Integrated five-phrase SemantiK prototype (offline fixture)

The historical standalone `SemantiK_only_phrase_prototype` is now consolidated into this repo as a **non-production, five-case regression fixture**, reusing the existing canonical `profiles/konstellation-explorer-3` artifacts rather than copying them. The real semantic planning/binding/coverage path runs, but final GF/PGF linearization is simulated; it does not qualify or activate a RuntimeSet.

```bash
python tools/phrase_prototype.py
python -m pytest -q tests/integration/test_phrase_prototype.py
```

See [`examples/phrase-prototype/README.md`](examples/phrase-prototype/README.md) and [`docs/23_FIVE_PHRASE_PROTOTYPE_CONSOLIDATION.md`](docs/23_FIVE_PHRASE_PROTOTYPE_CONSOLIDATION.md) for provenance, corpus checks, and the GF `unlexer` choice.

## Vérification des intégrations satellites (27 octobre 2026)

Voir [le contrôle de compatibilité et les limites de qualification](docs/Integration-Verification-2026-10-27.md). Les versions et statuts externes doivent être vérifiés avant tout déploiement.


## Defluens practical development handoff (inspection only)

GF WordBench exports `defluens.wordbench-sa-development-handoff/1.0` describing
GF pilot evidence and *suggested* SA↔GF operation correspondences. Check it via
`PYTHONPATH=src python tools/inspect_defluens_handoff.py semantik_handoff.json`.
This does not create an SA RuntimeSet, verify conformance or authorize release;
see [`docs/25_DEFLUENS_PRACTICAL_HANDOFF.md`](docs/25_DEFLUENS_PRACTICAL_HANDOFF.md).

### Defluens v0.5 development-only real GF preview

The CLI includes `preview-candidate --candidate-dir <dir> --runtime-set-id konstellation-fr-3 <request.json>`, which delegates to existing `CandidateConformance` and real GF. This is **not** a production render, release or shortcut around conformance. See `docs/reference/DEFLUENS_CANDIDATE_PREVIEW_v05.md`.

## Development interoperability — Defluens 15-intent catalog (v0.6)

The public `defluens-intents` CLI lists the bounded 15 practical intentions
and their candidate operation families (not a validated SA bridge or released
profile). See [`docs/reference/DEFLUENS_15_INTENTS_DEVELOPMENT_v06.md`](docs/reference/DEFLUENS_15_INTENTS_DEVELOPMENT_v06.md).

## Defluens typed French attributes — v0.7 candidate (development only)

The additive profile [`profiles/defluens-attribute-fr-1/`](profiles/defluens-attribute-fr-1/) exercises the **existing** `clause.copular_attribute` SA↔GF operation. A public `defluens-attribute-request` CLI command maps four explicit enumerated selections (subject, attribute, polarity, tense) into the canonical request structure. WordBench owns PGF build, RGL owns French morphology, and the existing `preview-candidate` command owns the hash-checked realization path. No alternate planner or fake text renderer has been added. See [`docs/reference/DEFLUENS_ATTRIBUTE_CANDIDATE_v07.md`](docs/reference/DEFLUENS_ATTRIBUTE_CANDIDATE_v07.md).

This profile is **not RELEASED**. GF compilation and surface-language acceptance must be verified with the installed official GF executable.

## Branch 04 functional-chain alignment

See [final-system reader/language boundaries](docs/26_BRANCH04_LANGUAGE_HANDOFF.md). This is a pinned-snapshot coordination note and does not override owner normative contracts or qualify public publication.

## Raccordement fédéré diK — candidat (23 novembre 2026)

Voir [`docs/22_DIK_FEDERATED_REGISTRY_READONLY.md`](docs/22_DIK_FEDERATED_REGISTRY_READONLY.md). Cette mise à jour fournit un précontrôle ou un index dérivé en lecture seule; aucune admission, migration ou publication n’est implicite.
