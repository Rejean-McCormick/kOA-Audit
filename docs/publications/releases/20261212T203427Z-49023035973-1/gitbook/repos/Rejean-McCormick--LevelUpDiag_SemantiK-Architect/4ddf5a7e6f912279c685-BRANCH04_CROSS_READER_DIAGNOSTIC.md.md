<!-- Frozen source: https://github.com/Rejean-McCormick/LevelUpDiag_SemantiK-Architect/blob/409990b98d47af1f8266b95e07b816f51456ac81/docs/BRANCH04_CROSS_READER_DIAGNOSTIC.md | commit: 409990b98d47af1f8266b95e07b816f51456ac81 | SHA-256: b709a1369d6bc2f9683323ad6ef474928c8a0fcca0c2c32b215b2a43372efb88 -->

<!-- kOA-dik-v6-cible-20261128:begin -->
> **Architecture cible kOA / diK V6 — 28 novembre 2026.** Lire [la cible de ce dépôt](ARCHITECTURE_CIBLE_DIK_V6.md). Wikidata exhaustif est le socle de diK ; les 14 langues de référence et l’alignement namespacé constituent la cible, non une activation. Les états de version et contrats ci-dessous restent applicables à l’exécution jusqu’à leur révision explicite.
<!-- kOA-dik-v6-cible-20261128:end -->

# Independent shared contract byte comparison — Branch 04 final-system integration

**Scope:** `TARGET_DESIGN` plus named local tests; not a public release, current Git HEAD or production assertion.

LevelUpDiag 2.3.0 remains an independent read-oriented diagnostic tool for SA: its ordinary `semantik`, `standard`, and `deep` campaigns retain their existing scope. The new **optional** `tools/check_shared_reader_contract.py` explicitly takes three checkout roots and compares the two duplicated Konstellation-Light reader contract files in SemantiK Architect, Runtime Orchestrator, and Spek. It is fail-closed on missing files or mismatch, emits an informative SHA-256 matrix, and returns `MATCHED_SOURCE_BYTES` or `BLOCKED`.

```bash
python tools/check_shared_reader_contract.py --architect /path/to/SA --orchestrator /path/to/SRO --spek /path/to/Spek
```

Matching source files mean the **exact bytes agree**, not that GF/PGF can render or that a RuntimeSet has been released, validated or deployed. The tool does not invoke owner private APIs, write to the checkouts, or issue publication permission.

**Next qualification stage:** run the target's exact code tests and real runtime conformance suite under approved deployment pins. Record failures separately; do not infer all 53 product repositories passed tests from snapshots.

