<!-- Frozen source: https://github.com/Rejean-McCormick/Konstellation-Publisher/blob/5323e86557c76242bf7b4216edaeb731eb08c1a5/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 5323e86557c76242bf7b4216edaeb731eb08c1a5 | SHA-256: 9e668f4bf076c6a852b6646757c74bd493c892d46895128d21945458a61b3f15 -->

# Konstellation-Publisher — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-KONSTELLATION-PUBLISHER-01 | P0 | À vérifier / adapter | Vérifier manifests, projection de diK, métadonnées de langue et contrôle C4; publication non implicite. |
| ML-KONSTELLATION-PUBLISHER-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-KONSTELLATION-PUBLISHER-03 | P1 | À qualifier | Tester déterminisme, séparation privé/public, couverture 6/14, rollback et refus d'export non admissible. |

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
