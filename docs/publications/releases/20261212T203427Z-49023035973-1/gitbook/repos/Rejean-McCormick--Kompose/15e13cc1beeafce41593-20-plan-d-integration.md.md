<!-- Frozen source: https://github.com/Rejean-McCormick/Kompose/blob/651bb95fd68d84a16fcfbf63dbfcf3bb9de01d2a/docs/20-plan-d-integration.md | commit: 651bb95fd68d84a16fcfbf63dbfcf3bb9de01d2a | SHA-256: 9c01541da118f94ae20ed2da71dd6d885a8dd47a3d212a33ed78011542cd4c9d -->

# 20 — Plan de développement et absorption progressive

Statut : **repo de référence exécutable**, non application scolaire en production. **Décision adoptée : Orgo porte l'autorité opérationnelle Tandem, KOMPOSE valide et simule les aperçus (ADR 0008).** Voir [l'inventaire des fonctions réellement codées](CURRENT_IMPLEMENTATION_AND_BOUNDARIES.md). Cette checklist est le chemin d'implémentation dans une équipe ou dans des applications clientes.

| Étape | Livrable | Critère d'acceptation | État |
|---|---|---|---|
| A | Domaines et schémas | exemples versionnés cohérents, règles explicites | **documenté / tests de référence** |
| B | Entry Door web | code expirant, SSO scolaire, rate-limit, reprise | à implémenter |
| C | Diagnostic | mesures comparables ou repli sûr, aménagements | à implémenter |
| D | Casting | solveur à contraintes, choix du tiers, explications privées, validation | à implémenter |
| E | Orchestration réelle **Orgo** (pas un second runtime KOMPOSE) | transactions, outbox, versions, pause/reprise et autorisations par Orgo | **simulation locale KOMPOSE seulement**; raccordement Orgo à qualifier |
| F | Kristals documentaires | sources validées, gestion de droits, revue éditoriale | lecteur démo; chaîne éditoriale à implémenter |
| G | Interfaces | console enseignant + UI Chromebook/tablette + accessibilité | à implémenter |
| H | Partenaires | adaptateurs KOR ou autres, contrats et tests | manifeste exemple |
| I | Exploitation scolaire | sécurité, législation locale, audits, politique rétention, pilote | à implémenter |

## Définition de « terminé » pour une première classe pilote

Un groupe scolaire réel ne doit être invité que lorsque SSO, autorisations, audit, approbation enseignante, données privées séparées, politiques de rétention, contenu historique vérifié, scénarios de panne et tests d'accessibilité sont réellement disponibles. **Les démonstrations fictives ne remplissent pas ces critères.**

## Absorption par d'autres composants

À chaque migration, inventorier le contrat consommé, fixer une version, reproduire les tests de référence chez le destinataire, documenter le nouvel owner, puis retirer l'implémentation transitoire. Le dépôt KOMPOSE peut rester le registre des invariants et des ADR même lorsque les fonctions seront réparties.
