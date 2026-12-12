<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/13_REALISATION.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 6c8a30377bac7c6f2224267823d0ff13a13b5d89eee868663a18a4e8f67718ca -->

# 13 — Plan de réalisation et livraison

Développer par tranches verticales, de la source jusqu'à l'assertion et sa consultation. Les lots expriment des dépendances, non un calendrier. Une livraison de documentation ne vaut pas mise en production.

| Lot | Livrable | Critère de sortie |
|---|---|---|
| L0 — Fondation | Registre neuf, catalogue, référentiels, identités humaines vérifiées | Intégrité, origine vérifiée, zéro acquisition documentaire |
| L1 — Domaine | Identités, sources, assertions, facettes, preuves, temps/espace | Collisions additives, autorité, index et schéma qualifiés |
| L2 — Découverte | Cinq routes, stock admissible, réemploi, NOISE | Toutes perspectives accessibles, protection des routes alternatives |
| L3 — Transport | SEL/ENR, SDK partagé, ZIP, reçus, corrections ciblées | Validation, réserves, idempotence, coupures et sécurité |
| L4 — Production | Deux modes, dix postes, dépôt durable, parcage et compléments | Retours hors ordre, transitions, redémarrage, réservations |
| L5 — Station | Parcours Produire/Explorer/Qualité/Administration, rapports et SmartAudit | Recette opérateur Windows ; toutes capacités fonctionnelles accessibles |
| L6 — Pilote | Éducation sur corpus réel | Tous concepts, qualité de preuves, rendement mesuré, aucune cause cachée |
| L7 — Campagne | Dix perspectives, plusieurs vagues, mise en service | Tests critiques L0–L6 réussis, performance documentée |
| L8 — Intégrations | Projections, fédération et maturation | Contrats propres, droits, lignée et autorité qualifiés |

Les lots L1–L5 peuvent avancer en parallèle lorsque les contrats communs sont stables. Ne pas construire tous les projecteurs avant de disposer de données réelles. L7 exige la qualification des capacités de production, exploration, qualité et exploitation ; L8 est indépendant de la production privée.

## 13.1 Livraison

Chaque livraison contient code versionné, manifeste d'intégrité, dépendances, tests et résultats observés, instructions courtes d'installation et prévol. Les changements de schéma du registre V9 passent par sauvegarde cohérente, transaction de mise à jour interne et contrôles. Aucun installateur ne doit écraser un registre. Le code est testable sur fixtures légères, puis sur les référentiels réels et Windows. Les schémas exécutables et le SDK sont livrés ensemble ; la version de chaque mission reste épinglée. Le registre actif n'est modifié qu'avec autorisation explicite.

## 13.2 Conditions de mise en service

Passer les scénarios critiques de la matrice de qualification, vérifier les fonctions de la carte de capacités et produire un rapport indiquant versions, environnement, données, mesures, résultats et écarts. Les contrats proposés de cette documentation sont normatifs pour la conception mais leurs validateurs restent à implémenter et tester. Toute capacité manquante est déclarée ; aucun résultat ni statut n'est fabriqué.
