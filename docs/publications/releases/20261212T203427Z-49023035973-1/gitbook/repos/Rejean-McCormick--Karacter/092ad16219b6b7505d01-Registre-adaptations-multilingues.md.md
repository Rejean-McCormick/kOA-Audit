<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Registre-adaptations-multilingues | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: 27b0207f24d2b2091f5d818aafa012ac06cb448fb5b17889b70fd74c8ff00077 -->

# Karacter — code et intégrations à mettre à jour

> **Registre source repris sans clôture de tâches** — `docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md`. Ce registre reste distinct de l’[architecture cible](Architecture-multilingue-cible).

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-KARACTER-01 | P1 | À vérifier / adapter | Vérifier modèles de personnage et export des variantes; pas de traduction automatique des noms propres. |
| ML-KARACTER-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-KARACTER-03 | P1 | À qualifier | Tester mêmes relations et identités entre langues, formes de nom attestées. |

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
- `docs/technical/01_ARCHITECTURE.md`
- `docs/ux/01_INFORMATION_ARCHITECTURE.md`
