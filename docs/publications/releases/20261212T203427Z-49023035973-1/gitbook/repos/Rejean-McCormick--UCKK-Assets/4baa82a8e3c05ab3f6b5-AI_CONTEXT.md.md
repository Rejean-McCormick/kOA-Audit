<!-- Frozen source: https://github.com/Rejean-McCormick/UCKK-Assets/blob/619fad86f897c683a97e9df35fa4d8d20dd0d427/docs/ai/AI_CONTEXT.md | commit: 619fad86f897c683a97e9df35fa4d8d20dd0d427 | SHA-256: 1c3b6f0c630ec09d3df355d55c7b0e93fa70f4338394504d35f392f210a6ab98 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<!-- kOA Doc Server · Docs IA · lot 03 · projet : UCKK_Assets · proposition dérivée à valider -->
# Contexte IA — UCKK_Assets

## Identité et périmètre observés

Corpus canonique de cours, ressources éducatives, identité graphique et assets UCKK; dépôt de contenu, non un moteur logiciel.

**Limite d'autorité :** Les ressources, licences, versions de canon et décisions éditoriales appartiennent au propriétaire UCKK; tout export exige les droits d’usage.

**Provenance :** `SmartDump_20261120_221507.zip` → `UCKK_Assets_Code_snapshot.zip` (20 novembre 2026). Les sources citées sont celles de cette capture; le propriétaire du dépôt conserve l'autorité sur les révisions présentes et futures.

## Avant toute proposition de modification

1. Déterminer si le travail demandé porte sur **un document, un contrat, une donnée, un exécutable ou un résultat dérivé**.
2. Consulter les fichiers propriétaires, dans cet ordre :
   - [`README.md`](../../README.md)
   - [`Integrations/creative-assets/README.md`](../../Integrations/creative-assets/README.md)
   - [`UCKK_Canon_v4/02_architecture-generale-kOA-UCKK-digital-ecosystem.md`](../../UCKK_Canon_v4/02_architecture-generale-kOA-UCKK-digital-ecosystem.md)

3. Vérifier les éventuels `AGENTS.md`, manifests, locks, schémas ou décisions de ce checkout; ne pas traiter cette fiche dérivée comme un substitut.
4. Cartographier producteur, consommateur, format, version et permissions pour chaque frontière franchie.

## Procédure adaptée

**Tâche type :** Identifier la version de cours et la provenance, distinguer matériel public, travail en cours et ressource sous droits; proposer un lot dérivé sans toucher au canon.

**Éviter précisément :** Le dépôt n’héberge ni Moodle ni le Publisher; ne pas inventer de commande de build ou de niveau de qualification logicielle.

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
