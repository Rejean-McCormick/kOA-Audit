<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK_Runtime_Orchestrator/blob/27ce93fb93a5a6cec5b638be318e3a106fe781de/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 27ce93fb93a5a6cec5b638be318e3a106fe781de | SHA-256: 2d19a31ce234339642157e204dd8ea4f4b050059af239e3eea359d37ce5097f5 -->

# SemantiK_Runtime_Orchestrator — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-SEMANTIK-RUNTIME-ORCHESTRATOR-01 | P0 | À vérifier / adapter | Le handoff Defluens est documenté comme bloqué en lecture seule; inspecter critères d'admission et schémas. |
| ML-SEMANTIK-RUNTIME-ORCHESTRATOR-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-SEMANTIK-RUNTIME-ORCHESTRATOR-03 | P1 | À qualifier | Tester refus par langue/capacité, promotion atomique et retour arrière. |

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
- `docs/ARCHITECTURE.md`
- `docs/ARCHITECTURE_CIBLE_DIK_V6.md`
- `docs/CONTRACTS.md`
- `docs/DIK_FEDERATION_V02_BOUNDARY.md`
- `docs/ai/MULTILINGUAL_ALIGNMENT_2026-11-26.md`
