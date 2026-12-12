<!-- Frozen source: https://github.com/Rejean-McCormick/LevelUpDiag_SemantiK-Architect/blob/409990b98d47af1f8266b95e07b816f51456ac81/docs/ai/INDEX.md | commit: 409990b98d47af1f8266b95e07b816f51456ac81 | SHA-256: b63a1a6901f50f2d267041469c7eedd67dd7723c8dbc0aa4c1b9e906edb5abf3 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<!-- kOA Doc Server · Docs IA · lot 03 · projet : LevelUpDiag_SemantiK_Architect · proposition dérivée à valider -->
# Navigation IA — LevelUpDiag_SemantiK_Architect

**Objet constaté :** Diagnostic externe de SemantiK Architect et des contrats de réalisation sémantique multilingue.

**Frontière de responsabilité :** SemantiK Architect reste propriétaire du code; ce LevelUpDiag produit des observations reproductibles et bornées.

**Source :** `SmartDump_20261120_221507.zip` → `LevelUpDiag_SemantiK_Architect_Code_snapshot.zip` (20 novembre 2026). Le chemin Windows est une déclaration de snapshot, pas une vérification de l'état actuel.

**Statut :** Documentation de navigation dérivée de sources propriétaires, à revoir. Ce document ne vaut ni profil d'ingénierie mesuré, ni certification, ni permission d'exécution.

## Ordre de lecture — fichiers réellement présents dans la capture

1. [`README.md`](../../README.md) — SHA-256 `ca5f6758ba888422…` dans la capture.
2. [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md) — SHA-256 `dfbb8e4c842aaf67…` dans la capture.
3. [`docs/AI_ADAPTATION_CONTRACT.json`](../../docs/AI_ADAPTATION_CONTRACT.json) — SHA-256 `8f36da0ec8abb755…` dans la capture.
4. [`docs/SECURITY_MODEL.md`](../../docs/SECURITY_MODEL.md) — SHA-256 `0f654953376a2833…` dans la capture.

## Parcours recommandé pour une intervention assistée par IA

1. Identifier la question, le sous-système concerné et les responsabilités du propriétaire.
2. Lire les documents ci-dessus **dans cet ordre**; consulter les contrats et consignes propriétaires plus récents si le checkout a évolué.
3. Lire le profil d’adaptation et les contrats de niveaux, épingler la version de SemantiK Architect, effectuer des tests de pipeline sur fixtures.
4. Établir les vérifications effectivement disponibles dans la révision locale, consigner les résultats et ne conclure qu'à l'intérieur du périmètre couvert.
5. Proposer les changements; demander une décision explicite avant toute écriture à effet, déploiement, publication ou promotion de preuves.

## Risque propre à ce dépôt

Un résultat de conformité sémantique n’équivaut ni à une certification linguistique GF ni à l’admission d’un RuntimeSet.

## Compléments

- [`AI_CONTEXT.md`](AI_CONTEXT.md) : règles de travail et frontières de confiance.
- `AGENTS.md` : s'il existe déjà chez le propriétaire, ses consignes priment sur ces propositions; sinon l'overlay peut en ajouter un sans remplacement.
- `PROFIL_INGENIERIE.md` : optionnel, uniquement après exécution réelle de RepoSurveyor sur un dépôt local et accord explicite pour sa copie.
- Le Framework Kristal v11 est un standard documentaire **facultatif** : lire le profil réellement verrouillé, sans imposer de migration.

## Multilingual alignment — 2026-11-26

Read the [dated owner-context addendum](MULTILINGUAL_ALIGNMENT_2026-11-26.md). It records the observed scope, authority and pending gates; it does not replace owner contracts or certify current code.
