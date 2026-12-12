<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Manager/blob/23e624cc29da20c3645859eba48f5a56af12da19/docs/00-vision/mission-et-perimetre.md | commit: 23e624cc29da20c3645859eba48f5a56af12da19 | SHA-256: d3e312f26e3489a01cb47c9eca466a3381a3ffee07dc82729c4f0c4b12d2bce3 -->

# Mission du produit et périmètre

**Phrase produit** : « Examiner, comprendre et maintenir un ensemble de Kristals locaux depuis un seul poste, grâce à des preuves traçables et des décisions prudentes. »

## Parcours dominant

**Sélectionner un dossier → inventorier → comprendre les problèmes → diagnostiquer les cibles applicables → classer les résultats → préparer un correctif → vérifier → exporter.** Une ouverture ou un refresh ne lance jamais une opération coûteuse sans action explicite.

## Utilisateurs

- **Opérateur local** : veut savoir quels Kristals sont actuels, incomplets ou bloqués et quelle action mène à une amélioration mesurable.
- **Mainteneur de contrats** : veut comparer états V9/V10/V11, preuves, empreintes et décisions sans perdre les anciens rapports.
- **Auteur sémantique** : veut rapprocher ARK/PRF/UNESCO/Wikidata du sens réellement attesté, avec validation humaine pour les ambiguïtés.
- **Mainteneur du produit** : veut des adaptateurs isolés, des migrations reproductibles et une matrice de tests.

## Inclus dans Manager

Inventaire, contenu descriptif, contrôle de fraîcheur, orchestrateur local de diagnostics, stockage des observations et preuves, aide aux classifications, historique, recherches, exports, gestion de plans de correction **séparés des sources**.

## Hors périmètre par défaut

Certifier automatiquement la vérité d'une assertion, écrire une classification canonique sans approbation, effectuer un push Git, activer une publication, modifier l'identité KQ/KP, exécuter du code trouvé dans un Kristal, déclencher une mise à jour réseau non sollicitée.

## Critères de réussite

Une interface sans parcours concurrent; zéro effacement silencieux; 127 identités corrélées sans collision; preuves persistantes et distinctes du canon; diagnostic correct pour le type de Kristal ou `NOT_APPLICABLE` avec explication; possibilité de restaurer l'ancien état après toute migration.
