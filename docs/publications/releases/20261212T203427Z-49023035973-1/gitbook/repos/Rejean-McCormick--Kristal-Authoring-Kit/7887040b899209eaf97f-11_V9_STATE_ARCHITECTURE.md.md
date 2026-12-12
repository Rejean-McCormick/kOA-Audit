<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Authoring-Kit/blob/6f51f9a8dece9874e0a6b40ace18020c9a606e49/docs/11_V9_STATE_ARCHITECTURE.md | commit: 6f51f9a8dece9874e0a6b40ace18020c9a606e49 | SHA-256: da55980146313c1ca4c05b31feb818c91708366b3f11874da8ca078e7578304d -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# 11 — V9 State Architecture for authors

## Logical Artifact

Owns domain-native logical content under a declared Logical Contract and commitment profile. Physical serialization or byte transport does not redefine logical meaning.

## State Snapshot

Combines members, pinned references, parent links and a deterministic State Commitment. Each referenced Kristal keeps its semantic ownership and revision.

## Materialization

A descriptor relates physical representations, segments, dictionaries, compression profiles and external locators to an exact Logical Artifact. Incomplete physical availability may be recorded rather than automatically repaired.

## Derivation

Derived search indexes, teaching views, Context Packs and AI summaries are outputs with traceable sources. They are not canonical unless admitted as a separately defined Logical Artifact.

## Runtime

Reader and execution environments may cache, index, display, simulate or query the state. A runtime is not a State Snapshot, and an authorized operational action cannot be inferred from the existence of a protocol document.
