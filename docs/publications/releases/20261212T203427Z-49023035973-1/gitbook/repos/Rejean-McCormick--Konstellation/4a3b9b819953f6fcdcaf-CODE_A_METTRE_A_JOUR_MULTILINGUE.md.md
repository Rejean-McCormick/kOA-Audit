<!-- Frozen source: https://github.com/Rejean-McCormick/Konstellation/blob/5c4e05b44d22395ebbceee22a785825b87c59c15/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 5c4e05b44d22395ebbceee22a785825b87c59c15 | SHA-256: ba42ff793b3f60b9025b1e488dc25edf9e871c9e444b2c8de6f77aeafd11efa7 -->

# Konstellation — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-KONSTELLATION-01 | P0 | À vérifier / adapter | Comparer lecteurs historiques, prévisualisation v11 et contrat de projection; brancher le lecteur diK V6 sans changer canon. |
| ML-KONSTELLATION-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-KONSTELLATION-03 | P1 | À qualifier | Tester les 14 codes, repli anglais italique partout, sélection/graphes invariants, cache par langue et révision, recherche d'alias désambiguïsée. |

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
- `contracts/upstream/README.md`
- `docs/01-architecture.md`
- `docs/24-api-contracts.md`
- `docs/ARCHITECTURE_CIBLE_DIK_V6.md`
- `docs/DIK_FEDERATION_V02_BOUNDARY.md`
- `docs/koreograph/01-architecture.md`
- `docs/koreograph/03-score-contracts.md`
