<!-- Frozen source: https://github.com/Rejean-McCormick/Konductor/blob/c75dba6669abd3dfee4414bdd94271481fe48f52/docs/ai/AI_CONTEXT.md | commit: c75dba6669abd3dfee4414bdd94271481fe48f52 | SHA-256: a469c7310ddfe8a465783e31105fda34f1d6165146b35373e45b1261de3c6566 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<!-- kOA Doc Server · Docs IA · lot 03 · projet : Konductor · proposition dérivée à valider -->
# Contexte IA — Konductor

## Identité et périmètre observés

Conception d’un plan de contrôle pour l’orchestration durable de travaux autonomes IA bornés.

**Limite d'autorité :** Les documents de conception délimitent le runtime, les policies, points de contrôle et observabilité; aucun exécuteur complet ne peut être présumé dans cette capture documentaire.

**Provenance :** `SmartDump_20261120_221507.zip` → `Konductor_Code_snapshot.zip` (20 novembre 2026). Les sources citées sont celles de cette capture; le propriétaire du dépôt conserve l'autorité sur les révisions présentes et futures.

## Avant toute proposition de modification

1. Déterminer si le travail demandé porte sur **un document, un contrat, une donnée, un exécutable ou un résultat dérivé**.
2. Consulter les fichiers propriétaires, dans cet ordre :
   - [`README.md`](../../README.md)
   - [`docs/Konductor_Initial_Technical_Design.md`](../../docs/Konductor_Initial_Technical_Design.md)
   - [`docs/References/Nexussy_AI_Architecture_Report.md`](../../docs/References/Nexussy_AI_Architecture_Report.md)

3. Vérifier les éventuels `AGENTS.md`, manifests, locks, schémas ou décisions de ce checkout; ne pas traiter cette fiche dérivée comme un substitut.
4. Cartographier producteur, consommateur, format, version et permissions pour chaque frontière franchie.

## Procédure adaptée

**Tâche type :** Lire la vision et le design technique, définir les entrées/sorties et les refus, puis rechercher explicitement l’implémentation et les preuves avant toute revendication.

**Éviter précisément :** Les descriptions d’agents, workflows ou intégrations dans les références ne constituent pas des capacités livrées.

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
