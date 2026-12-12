<!-- Frozen source: https://github.com/Rejean-McCormick/kristal-public/blob/6d00d17639514f3755fa39ba9e026f981dc3ec09/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 6d00d17639514f3755fa39ba9e026f981dc3ec09 | SHA-256: 05f0a2ec160318629cad94abf0b15d87a573062a17873d1e97e4ffdf2ec4ffef -->

# kristal-public — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-KRISTAL-PUBLIC-01 | P0 | À vérifier / adapter | Vérifier surface publique et contrôles de projection, préserver règles C4. |
| ML-KRISTAL-PUBLIC-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-KRISTAL-PUBLIC-03 | P1 | À qualifier | Tester manifeste de langues, intégrité, droits, version et offline, aucune fuite de texte privé. |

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
- `docs/DIK_FEDERATION_V02_BOUNDARY.md`
