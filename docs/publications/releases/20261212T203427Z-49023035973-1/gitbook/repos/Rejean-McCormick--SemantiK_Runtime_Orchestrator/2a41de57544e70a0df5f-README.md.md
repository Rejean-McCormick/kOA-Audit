<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK_Runtime_Orchestrator/blob/27ce93fb93a5a6cec5b638be318e3a106fe781de/README.md | commit: 27ce93fb93a5a6cec5b638be318e3a106fe781de | SHA-256: 2808c0fad615f823b087d6dc2b620c19c89af1b7c90cec8515040aff990f7998 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](docs/MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# SemantiK Runtime Orchestrator 1.2.1

Independent fail-closed release orchestrator for SemantiK Architect RuntimeSets. The **1.2.0 compatibility baseline** with SemantiK Architect **1.3.0-alpha.2** remains preserved in **1.2.1**, which adds the read-only, blocked Defluens development-handoff inspection. The orchestrator stays outside all source/knowledge/context semantic authority boundaries.

The orchestrator owns release coordination only:

```text
GF / Wordbench artifacts
  -> SA conformance + validation
  -> diagnostics/evidence
  -> transactional promotion / rollback
  -> RuntimeSet activation
```

The current ecosystem baseline is Kristal/Kristall `7.0.0-draft.3.2` with portable `kristal_state/6.0`, but those are **communication-input** semantics handled upstream by SemantiK Architect ACLs. This repository does not import Kristal/Kristall, DaaT/Interaction Kernel, Kompiler, EncyK, Médiathèque, Orgo, LevelUpDiag, GF Wordbench, or SemantiK Architect internals.

**DaaT** (`daat`) may exist in an upstream interaction path toward Kristal, but it has no role in RuntimeSet promotion. **Kompiler** context assembly likewise has no role in release validity. Runtime release decisions are based only on immutable grammar/runtime artifacts, conformance evidence, diagnostics and configured deployment gates.

Existing `sa_version_range = ">=1.0,<2.0"` remains compatible with SemantiK Architect 1.3 alpha.

After a real `Konstellation.pgf` has been compiled in the SemantiK Architect profile-3 directory, `examples/konstellation-fr-3.json` can be used with the direct prebuilt-PGF path. Production release gates remain fail-closed.

Run:

```bash
python -m pytest -q
```

## Defluens pilot evidence is never a release input

Run `semantik-runtime-orchestrator inspect-development-handoff <handoff.json>`
for an explicit **BLOCKED** verdict. Use the existing `inspect-wordbench` and
SA release transaction for a genuine READY release. This inspection is read-only.

## Branch 04 functional-chain alignment

See [final-system reader/language boundaries](docs/BRANCH04_LANGUAGE_RUNTIME_BOUNDARY.md). This is a pinned-snapshot coordination note and does not override owner normative contracts or qualify public publication.

## Raccordement fédéré diK — candidat (23 novembre 2026)

Voir [`docs/DIK_FEDERATED_REGISTRY_BOUNDARY.md`](docs/DIK_FEDERATED_REGISTRY_BOUNDARY.md). Cette mise à jour fournit un précontrôle ou un index dérivé en lecture seule; aucune admission, migration ou publication n’est implicite.
