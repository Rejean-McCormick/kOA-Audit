<!-- Frozen source: https://github.com/Rejean-McCormick/Konstellation/blob/5c4e05b44d22395ebbceee22a785825b87c59c15/docs/adr/ADR-0008-planner-renderer-separation.md | commit: 5c4e05b44d22395ebbceee22a785825b87c59c15 | SHA-256: 20c48928744f4c299fa135eee6441b9813ce64df689874f62ff95d9f95548753 -->

# ADR-0008 — Séparer planner, projection et renderer

- Statut : accepté

## Décision

Le Navigation Planner choisit les recettes. Le Projection Service construit des DTOs bornés. Le Renderer affiche ces DTOs.

## Raisons

- testabilité ;
- sécurité ;
- déterminisme ;
- réutilisation cross-domain ;
- possibilité de fallback ;
- possibilité d'optimiser projection et UI indépendamment.

## Interdiction

Un renderer ne doit pas exécuter sa propre logique de policy ou inventer une query cachée hors contrat.
