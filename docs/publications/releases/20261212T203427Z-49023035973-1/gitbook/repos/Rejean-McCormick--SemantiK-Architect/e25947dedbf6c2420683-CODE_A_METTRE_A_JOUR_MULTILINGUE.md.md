<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK-Architect/blob/a90c3832f3afb269ad8829b597cb0b2913588d3c/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: a90c3832f3afb269ad8829b597cb0b2913588d3c | SHA-256: 39db0267514b3d2aaf2ef6855e01d2887ffa092540ee019dd1ba4a0f246f53bb -->

# SemantiK-Architect — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-SEMANTIK-ARCHITECT-01 | P0 | À vérifier / adapter | Vérifier lexical contract lock, lecteur fédéré et language conformance; adapter les interfaces sous contrôle propriétaire, pas de patch runtime. |
| ML-SEMANTIK-ARCHITECT-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-SEMANTIK-ARCHITECT-03 | P1 | À qualifier | Tester même sens pour chaque réalisation, lexèmes/sens/formes distincts, unités, négation, quantification, refs et RuntimeSet exact. |

## Conditions de réalisation

1. Inspecter les implémentations réelles, tests et schémas propriétaires; préciser chemins et fonctions, identifier ce qui est déjà conforme. Pour un dépôt de contenu ou de spécification, adapter les métadonnées et outils propriétaires en amont plutôt que créer du code local inutile.
2. Si un contrat doit évoluer, préparer la révision propriétaire et ses fixtures; ne pas changer un pin, un lock, une autorisation, une publication ou une identité implicitement.
3. Implémenter uniquement l’écart confirmé; tester les profils supportés et au moins une langue hors profil quand le produit est extensible, sans déclarer 80 langues grammaticalement validées.
4. Enregistrer preuves, versions, résultats et périmètre. Fermer une tâche uniquement après vérification; aucun statut de release automatique.

## Sources documentaires à vérifier

- `AGENTS.md`
- `README.md`
- `docs/ai/AI_CONTEXT.md`
- `docs/ai/INDEX.md`
- `docs/07_LEXICAL_CONTRACT_LOCK.md`
- `docs/ARCHITECTURE_CIBLE_DIK_V6.md`
- `docs/DIK_FEDERATION_V02_BOUNDARY.md`
- `docs/adr/ADR-0001-single-canonical-architecture.md`
- `docs/ai/MULTILINGUAL_ALIGNMENT_2026-11-26.md`
- `docs/reference/MULTILINGUAL_CANDIDATE_MATRIX.md`
