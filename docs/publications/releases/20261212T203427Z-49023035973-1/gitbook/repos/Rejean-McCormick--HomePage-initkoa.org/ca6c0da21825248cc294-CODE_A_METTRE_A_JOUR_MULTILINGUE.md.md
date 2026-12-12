<!-- Frozen source: https://github.com/Rejean-McCormick/HomePage-initkoa.org/blob/052e0de6c2ee7ab50ec114c44dabc21854e46f18/docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md | commit: 052e0de6c2ee7ab50ec114c44dabc21854e46f18 | SHA-256: 827daa5148634f010f1693e3600a753e3b6ddfa7169589d9c3b68397eb2b2d1a -->

# HomePage-initkoa.org — code et intégrations à mettre à jour

**Registre de développement séparé de l’architecture cible.** Source : export documentaire kOA du 30 novembre 2026 UTC (partiel). Aucun audit exhaustif des exécutables : les constats ci-dessous sont documentaires; les adaptations restent à confirmer par inspection du code et tests. Les chemins cités sont des documents d’entrée, pas des fichiers de code supposés défaillants.

| ID | Priorité | État | Travail |
|---|---|---|---|
| ML-HOMEPAGE-INITKOA-ORG-01 | P1 | À vérifier / adapter | Vérifier chaînes et contenu statique, sans exposer diK privé. |
| ML-HOMEPAGE-INITKOA-ORG-02 | P1 | À vérifier | Cartographier les points de consommation linguistique et les champs de langue/ID/révision; réutiliser le contrat propriétaire et l’adaptateur diK là où il y a des concepts, sans dépendance diK artificielle. |
| ML-HOMEPAGE-INITKOA-ORG-03 | P1 | À qualifier | Tester navigation, URLs, hreflang si approprié, RTL, et confidentialité des exports. |

## Conditions de réalisation

1. Inspecter les implémentations réelles, tests et schémas propriétaires; préciser chemins et fonctions, identifier ce qui est déjà conforme. Pour un dépôt de contenu ou de spécification, adapter les métadonnées et outils propriétaires en amont plutôt que créer du code local inutile.
2. Si un contrat doit évoluer, préparer la révision propriétaire et ses fixtures; ne pas changer un pin, un lock, une autorisation, une publication ou une identité implicitement.
3. Implémenter uniquement l’écart confirmé; tester les profils supportés et au moins une langue hors profil quand le produit est extensible, sans déclarer 80 langues grammaticalement validées.
4. Enregistrer preuves, versions, résultats et périmètre. Fermer une tâche uniquement après vérification; aucun statut de release automatique.

## Sources documentaires à vérifier

- `docs/FINAL_SYSTEM_ARCHITECTURE.md`
- `docs/reading-db-upgrade/00-overview.md`
