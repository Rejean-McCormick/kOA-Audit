<!-- Frozen source: https://github.com/Rejean-McCormick/LevelUpDiag-Orgo/blob/7b4ba5af323d1d2c5b28d3a1f1a97c922a2911f6/docs/ai/AI_CONTEXT.md | commit: 7b4ba5af323d1d2c5b28d3a1f1a97c922a2911f6 | SHA-256: 64e0665897916a544cf4e631f58323cb912f759ca22fdbf068bdecd02ac1d7df -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<!-- kOA Doc Server · Docs IA · lot 03 · projet : LevelUpDiag-Orgo · proposition dérivée à valider -->
# Contexte IA — LevelUpDiag-Orgo

## Identité et périmètre observés

Application autonome de diagnostic Orgo et de son écosystème avec campagne et interface Windows.

**Limite d'autorité :** Le diagnostic observe Orgo sans se substituer aux tests internes ni à la décision de qualification/release de son propriétaire.

**Provenance :** `SmartDump_20261120_221507.zip` → `LevelUpDiag-Orgo_Code_snapshot.zip` (20 novembre 2026). Les sources citées sont celles de cette capture; le propriétaire du dépôt conserve l'autorité sur les révisions présentes et futures.

## Avant toute proposition de modification

1. Déterminer si le travail demandé porte sur **un document, un contrat, une donnée, un exécutable ou un résultat dérivé**.
2. Consulter les fichiers propriétaires, dans cet ordre :
   - [`README.md`](../../README.md)
   - [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md)
   - [`docs/LEVEL_CONTRACT.md`](../../docs/LEVEL_CONTRACT.md)
   - [`docs/SECURITY_MODEL.md`](../../docs/SECURITY_MODEL.md)

3. Vérifier les éventuels `AGENTS.md`, manifests, locks, schémas ou décisions de ce checkout; ne pas traiter cette fiche dérivée comme un substitut.
4. Cartographier producteur, consommateur, format, version et permissions pour chaque frontière franchie.

## Procédure adaptée

**Tâche type :** Choisir baseline ou écosystème, cibler la copie Orgo, vérifier les dépendances et distinguer émulateur Android et appareil physique volontaire.

**Éviter précisément :** Ne pas lancer des tests USB/ADB sur appareil réel sans choix explicite ni exporter les informations d’un téléphone.

**Contrôles attendus avant la conclusion :** identifier les tests, validateurs et rapports réellement présents sur le système cible; exécuter uniquement ceux qui sont non destructifs et appropriés; relier chaque résultat à une révision et un environnement précis. En absence de code/test (ou si les sources sont insuffisantes), écrire « non vérifié », jamais « PASS ».

## Utilisation par kOA Doc Server

- **Lecture et export :** n'inclure que les documents explicitement sélectionnés, avec chemins relatifs, empreintes et provenance.
- **RepoSurveyor :** profils mesurés séparément à partir du code local. Ne pas fabriquer `ENGINEERING_PROFILE.md` depuis cette fiche; l'alias français est `PROFIL_INGENIERIE.md` après génération réelle.
- **Diagnostics :** observations datées, preuves historiques et états certifiés restent distincts. Aucune promotion automatique.
- **Wikis et vues :** documents dérivés, jamais propriétaires des contrats ni des permissions.
- **Confidentialité :** filtrer secrets, données personnelles, médias sous droits, caches, backups et rapports privés avant un ZIP de contexte IA.
- **Standard Kristal Framework v11 :** si pertinent, consulter le cadre comme référence possible, sans l'exiger pour naviguer ni forcer une migration du profil historique du dépôt.

## État de cette fiche

`DOCUMENTATION_REDACTIONNELLE_A_REVOIR` : elle facilite le démarrage d'un agent, mais **ne prouve aucun état d'intégration, publication, conformité ni maturité**.
