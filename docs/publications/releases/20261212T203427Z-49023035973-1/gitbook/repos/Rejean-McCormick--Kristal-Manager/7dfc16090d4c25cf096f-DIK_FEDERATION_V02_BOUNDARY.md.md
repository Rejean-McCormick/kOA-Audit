<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Manager/blob/23e624cc29da20c3645859eba48f5a56af12da19/docs/DIK_FEDERATION_V02_BOUNDARY.md | commit: 23e624cc29da20c3645859eba48f5a56af12da19 | SHA-256: d06f62447ad349944eee00aee76504573d69a8cad02033476a6b360b06150205 -->

<!-- kOA-dik-v6-cible-20261128:begin -->
> **Architecture cible kOA / diK V6 — 28 novembre 2026.** Lire [la cible de ce dépôt](ARCHITECTURE_CIBLE_DIK_V6.md). Wikidata exhaustif est le socle de diK ; les 14 langues de référence et l’alignement namespacé constituent la cible, non une activation. Les états de version et contrats ci-dessous restent applicables à l’exécution jusqu’à leur révision explicite.
<!-- kOA-dik-v6-cible-20261128:end -->

# Kristal Manager — inventory versus semantic authority

**Coordination note, 24 November 2026.** Manager owns instance inventory,
not the Framework-defined identity mapping or the domain owner's active
v11 revision. An index with multiple declared canonical artifacts is not an
active-revision marker. Do not choose by date, directory name, size,
preferred wording or most frequent Wikidata QID.

diK provides derived evidence keyed by `(namespace_id, KQ/KP)` and typed
external Wikidata Q/P. A diK `/0.2` operator decision pins the index,
registry, crosswalk, inspected graph and catalog SHA-256 but remains a
**read-only view selection**, not Manager authorization for synchronization,
activation or editing. Keep separate fields for inventory, source validity,
derived selection, Framework authority and release approval.

No instance state, catalog selection, Git remote or persisted source is
modified by this note. Historical v9/v10 inventory stays readable.
