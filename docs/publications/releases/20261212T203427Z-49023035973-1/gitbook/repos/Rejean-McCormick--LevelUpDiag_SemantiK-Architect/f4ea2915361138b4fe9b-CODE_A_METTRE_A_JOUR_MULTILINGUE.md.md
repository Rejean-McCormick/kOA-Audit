<!-- Frozen source: https://github.com/Rejean-McCormick/LevelUpDiag_SemantiK-Architect/blob/409990b98d47af1f8266b95e07b816f51456ac81/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 409990b98d47af1f8266b95e07b816f51456ac81 | SHA-256: d5a665954f4b66bf523c9d10928b48ea17b3bfa0b04e3e7a7ce18fb053c77fe0 -->

# LevelUpDiag_SemantiK-Architect — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-LEVELUPDIAG-SEMANTIK-ARCHITECT-01 | P1 | À vérifier / adapter | Inspecter profils et rapports pour la traçabilité langue/révision et adapter les tests des surfaces réellement concernées; pas de qualification par simple présence de fichier. |
| ML-LEVELUPDIAG-SEMANTIK-ARCHITECT-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-LEVELUPDIAG-SEMANTIK-ARCHITECT-03 | P1 | À qualifier | Vérifier mêmes verdicts et IDs de tests entre locales, distinction libellé/phrase/runtime/publication, statut absent/non testé/échec, confidentialité des rapports. Ne lancer que les tests applicables à la cible. Distinguer contrat sémantique, réalisation GF et RuntimeSet admis. |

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
- `docs/ai/MULTILINGUAL_ALIGNMENT_2026-11-26.md`
