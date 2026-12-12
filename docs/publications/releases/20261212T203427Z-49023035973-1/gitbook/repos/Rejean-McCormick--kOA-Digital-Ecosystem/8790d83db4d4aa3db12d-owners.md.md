<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/multilingual/owners.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: ad58d0cc63cfdc5331e7d8ffc8ea4006120348c17e642d342511d06b5c3b0e74 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../../../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../../../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# Owners and observed versions

> **Architecture cible — décision du 28 novembre 2026.** La cible commune est un diK fondé sur le miroir lexical universel Wikidata ; les matrices de capacités et états ci-dessous restent des observations historiques, pas les limites de la cible. Voir [la nouvelle référence](ARCHITECTURE_CIBLE_LANGUES_2026-11-28.md). Le texte historique ci-dessous décrit son contexte d’origine ; il ne doit pas être interprété comme la cible finale. Les contrats effectivement adoptés restent applicables jusqu’à leur révision explicite.


**OBSERVED_SNAPSHOT / DOCUMENTED.** Versions below are claims in the supplied documents, not live installed versions. The eight production-related components came from the Doc Server export (documentation only); the three GF snapshots and historical audit archive provide separate evidence.

| Owner | Version or checkpoint | Authority | Reported state | Remaining gate |
|---|---|---|---|---|
| GF_RGL_AI_Compendium | source_grounded_provisional | RGL engineering knowledge and routing | 56 patterns, 15 model profiles, 179 accepted / 2 quarantined evidence records; not release-ready. | Revalidate exact external source locators and owner signatures; compiler and human review remain external. |
| GF_Wordbench | 1.4.0 | GF compilation, scenario evidence and hash-bound linguistic qualification | 20 prepared practical pilots; 14 focus languages × 15 intents; candidate handoff inspector. | Exact inputs, GF build and scenarios, owner gold/review evidence; never infer release from pilot. |
| GF_Observatory | 1.0.0rc1 | Independent evidence read model | Reads defluens.pilot-batch/1.0 for 14 × 15; not canonical Wordbench release evidence. | Validate real canonical bundles and Windows integration separately; no compilation, gold approval or activation. |
| Grammatical_Framework-Albanian | GF 3.12 / checkpoint 2026-11-02 | Sqi RGL grammar, morphology, syntax and lexicon | 58/58 compile; 51/52 required scenarios; overall FAIL at C0369; 2786 other warnings reported. | Source-locked reproduction, evidence for future progressive, independent linguistic review; no R4 claim. |
| GF Audit | GF 3.12.0 / 2026-09-16 | Historical compilation diagnostics | Run 20260916_154149: ExtendSqi, one ambiguous failure; historical evidence only. | Locate tool source separately; never reinterpret historical FAIL as current code status. |
| ars-magna-defluens | 0.11.2 | Local structured multilingual communication orchestration | Nov 5 FR/EN 28/28 automated candidates, 14 parity pairs; zero human reviews; no release or activation. | Keep six-operation FR/EN candidate profile distinct from 14×15 practical lab; owner review and release gates. |
| diK | README alpha.12 header / reported 1.0.0a16 on Nov 24 | Reviewed lexical resources and external crosswalk evidence | Header stale against later dated README notes; draft.3 pin preserved; 13 target locales, historical no retained. | Owner confirms local pyproject, pin and inventory; compare exact schemas to draft.4; no automatic activation or identity mutation. |
| SemantiK-Architect | 1.3.0-alpha.2 | Typed CommunicationRequest/1.0 planning and realization | Portable kristal_state/6.0; historical 7.0.0-draft.3.2 ecosystem baseline; diK preflight integrity only. | Approved v11 ACL and exact producer/consumer conformance; qualified external GF/PGF RuntimeSet. |
| SemantiK_Phrase_Ops_Console | 0.4.1 | Candidate diagnostics and preparation | active16: 128 technical probes; 121 advertised + 7 disabled; counts describe policy/expected gates, not a new run. | Wordbench handoff release_authorized=false/release_eligible=false; separate review and approval. |
| SemantiK_Runtime_Orchestrator | 1.2.1 | Fail-closed transactional release coordination and activation | 1.2.0 compatibility baseline with SA 1.3.0-alpha.2 preserved; Defluens development handoff BLOCKED. | Immutable artifacts, SA validation, diagnostics and configured deployment gates; reject incomplete evidence. |
| LevelUpDiag_SemantiK-Architect | 2.3.0 | Independent SA diagnostics | Profile aligned through SA 1.3.0-alpha.2; missing deployed RuntimeSet is WARN, not a source failure. | Pin exact tested artifacts; separate source checks from real-runtime checks; no release authorization. |
| Spek | 0.5.0 (README) | Editorial composition and authorized publication | FR/EN/IT illustrative fixtures, not certified SA output; read-only diK bridge. | Explicit typed requests, real qualified RuntimeSet, editorial approval, privacy/license and target authorization. |

## Kristal version reconciliation

- C0 audit VER-002 records Framework `11.0.0-draft.4` versus diK `11.0.0-draft.3`. This is a dated observation, not a directive to change pins. DOC-002/DOC-009/VER-002 remain historically deferred.
- SA, Orchestrator and LevelUpDiag document the `7.0.0-draft.3.2` ecosystem baseline and portable `kristal_state/6.0` communication contract. The latter is an adopted interface, not a Framework v11 payload.
- Spek does not authenticate canonical Kristal commitments; its v9/v10/v11 references are context-specific. No generic v11-derived-view to SA ACL is qualified in the Branch 04 notes.
- diK `/0.2` derived view selection pins graph and registry-related hashes, not semantic canon. Preserve historical 14-language artifacts; do not replace `no` with `nb` automatically.
- C0 does not own any of these contracts. No framework dependency, schema, lock, registry or RuntimeSet is changed.

## Exact source pointers

See [evidence.json](evidence.json) for owner-relative paths, source archive hashes and individual file hashes.
