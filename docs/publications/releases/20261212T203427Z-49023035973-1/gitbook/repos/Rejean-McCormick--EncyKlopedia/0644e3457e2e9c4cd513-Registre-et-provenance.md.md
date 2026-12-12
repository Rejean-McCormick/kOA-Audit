<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Registre-et-provenance | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: baed8b93540803710195cf19c0bfda83fdbef95800a51f94a9d8cf7d2a22a28a -->

# Registre privé et provenance

V9 utilise un registre SQLite natif `encyk.v9.registry/3`. Une génération isole son patrimoine et ses artefacts. Les acquisitions historiques ne sont pas automatiquement réintroduites dans une génération neuve.

## Modèle logique

```mermaid
graph TD
  N[Entités / personnes] --> A[Assertions]
  A --> F[Facettes branche/concept]
  A --> P[Preuves localisées]
  S[Source et révision immuables] --> P
  P --> O[Occurrences de mission]
  M[Missions] --> O
  M --> R[Réservations et reçus]
```

Les tables de travail documentées comprennent notamment `nodes`, `node_labels`, `sources`, `claims`, `claim_facets`, `evidence`, `occurrences`, `candidates`, `missions`, `reservations`, `deposits` et `receipts`. Il s'agit d'un aperçu : le schéma effectivement livré dans `store.py` reste la référence.

## Invariants

- Une source épinglée conserve page, révision, contenu et empreinte. Une nouvelle révision est distincte.
- Une assertion possède une identité commune ; les facettes et preuves ne la dupliquent pas.
- Une réservation globale de page empêche plusieurs postes de traiter simultanément la même page, y compris selon des révisions différentes.
- Le reçu, le dépôt brut et l'empreinte permettent d'identifier les retours et de garantir un rejeu sans doublon.
- Les acquisitions validées et les erreurs historiques sont conservées ; une reprise n'est pas une purge.

Les états opérationnels comprennent notamment PREPARING, READY et SENT pour les missions ouvertes, et PENDING, SELECTED, HOLD, BLOCKED ou NOISE_FILTERED pour les candidats. Consulter le contrat de version pour la liste complète et les transitions autorisées.

La navigation inverse est dérivée des relations existantes. Une contradiction privée peut être conservée avec ses preuves ; la présence d'une preuve littérale ne vaut pas validation scientifique. Aucun état du registre privé ne confère automatiquement une admission KQ/KP/KA/KS.

[[Human-Mesh]] · [[SmartAudit]] · [[Federation-Kristal-et-diK]]
