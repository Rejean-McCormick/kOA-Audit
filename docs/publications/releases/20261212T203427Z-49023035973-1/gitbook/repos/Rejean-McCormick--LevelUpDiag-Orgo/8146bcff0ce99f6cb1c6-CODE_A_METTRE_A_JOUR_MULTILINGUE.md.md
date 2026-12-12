<!-- Frozen source: https://github.com/Rejean-McCormick/LevelUpDiag-Orgo/blob/7b4ba5af323d1d2c5b28d3a1f1a97c922a2911f6/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 7b4ba5af323d1d2c5b28d3a1f1a97c922a2911f6 | SHA-256: 7900c9599bcae09cf2d1eca4a140589450d2bf57706d88cae0cf50cd23e1f54c -->

# LevelUpDiag-Orgo — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-LEVELUPDIAG-ORGO-01 | P1 | À vérifier / adapter | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-ORGO-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-LEVELUPDIAG-ORGO-03 | P1 | À qualifier | Vérifier mêmes verdicts et IDs de tests entre locales, distinction libellé/phrase/runtime/publication, statut absent/non testé/échec, confidentialité des rapports. Ne lancer que les tests applicables à la cible. |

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
