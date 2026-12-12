<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Workflow-de-production | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: ccc32f4f56aca06a5a4acd6a3997612d952dace248b91e3cfe0887253945f539 -->

# Workflow de production

```mermaid
graph TD
  H[Human Mesh et perspectives UNESCO] --> D[Découverte bornée]
  D --> S[SEL : pertinence]
  S -->|SELECT| E[ENR : empreinte documentaire]
  S -->|HOLD| R[Réexamen]
  S -->|REJECT| J[Décision conservée]
  E --> T[Dépôt et import transactionnel]
  T --> P[Patrimoine commun : assertions et preuves]
  P --> H
  P --> A[Signaux de qualité et revue]
  A --> C[Complément justifié si utile]
```

## Découvrir et préparer

Les index fournissent des pistes ; les curseurs permettent une exploration progressive. La sélection apprécie les candidats au regard des concepts. L'enrichissement se fonde sur les sources effectivement matérialisées et épinglées à une révision.

La qualification locale DEV.3 a rapporté des SEL de 300 candidats et des ENR jusqu'à 60 articles, avec une enveloppe documentaire souple autour de 70 000 mots et un traitement isolé pour un article volumineux. Ce sont des capacités de préparation, pas des quotas d'assertions ni des promesses de durée de conversation. Les paramètres du pack exact prévalent.

## Acquérir sans freiner inutilement

L'IA assimile le corpus, extrait une empreinte riche et conserve les nuances, les relations et les citations. Le système contrôle les identités, références et preuves à l'import. Un fait invalide ne doit pas annuler les autres faits valides du retour. Les erreurs et la couverture demeurent traçables.

## Réemployer et compléter

Les sources sont immuables à révision donnée. Les assertions exactes déjà présentes ne sont pas recréées en cas de collision ; des preuves ou occurrences nouvelles peuvent s'y rattacher. Une nouvelle facette justifiée ne fabrique ni assertion ni preuve. Une contradiction n'est pas effacée silencieusement. Les compléments se fondent sur une lacune réelle, pas sur un seuil arbitraire de productivité.

[[Bibliotheque-et-guidage-IA]] · [[Registre-et-provenance]] · [[Qualite-et-reprises]]
