<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Authoring-Kit/blob/6f51f9a8dece9874e0a6b40ace18020c9a606e49/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 6f51f9a8dece9874e0a6b40ace18020c9a606e49 | SHA-256: d692c6ad1444a046b752f382f5abf9e76877a0b68400a26476a04228cf589f92 -->

# Kristal-Authoring-Kit — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-KRISTAL-AUTHORING-KIT-01 | P0 | À vérifier / adapter | Vérifier contrat Kit/diK et migrations; préserver le pin Framework en vigueur. |
| ML-KRISTAL-AUTHORING-KIT-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-KRISTAL-AUTHORING-KIT-03 | P1 | À qualifier | Tester sauvegarde et roundtrip des langues, rejet de collisions, sélection canonique explicite, aucune promotion de candidat implicite. |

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
- `docs/11_V9_STATE_ARCHITECTURE.md`
- `docs/24_CONSOLIDATION_CONSUMER_CONTRACTS.md`
- `docs/27_DIK_INTEGRATION.md`
- `docs/ARCHITECTURE_CIBLE_DIK_V6.md`
- `docs/DIK_FEDERATION_V02_BOUNDARY.md`
