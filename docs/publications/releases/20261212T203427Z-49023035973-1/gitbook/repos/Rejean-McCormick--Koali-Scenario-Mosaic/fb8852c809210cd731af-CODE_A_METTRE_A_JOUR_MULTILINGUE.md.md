<!-- Frozen source: https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/c5842426ca762ae3faae40d9efbcc92a8ba83888/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: c5842426ca762ae3faae40d9efbcc92a8ba83888 | SHA-256: 3917d2bc2ba7acb628d030a74df4eae0b7abf55454ad3a500e1df5b42539aa15 -->

# Koali-Scenario-Mosaic — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-KOALI-SCENARIO-MOSAIC-01 | P1 | À vérifier / adapter | Corpus bilingue documenté; vérifier extension des langues et gabarits sans multiplier les scénarios. |
| ML-KOALI-SCENARIO-MOSAIC-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-KOALI-SCENARIO-MOSAIC-03 | P1 | À qualifier | Tester cohérence des cartes entre langues et liens stables. |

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
- `docs/01_MASTER_ARCHITECTURE.md`
- `docs/12_SITE_INFORMATION_ARCHITECTURE.md`
- `docs/40_BILINGUAL_ARCHITECTURE.md`
- `docs/60_V2_PROBLEM_FIRST_ARCHITECTURE.md`
