<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](docs/MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# Contributor instructions

## kOA-Diag private handoff — stabilized A19.2

For current operation see [A18 private readiness and acceptance recipe](docs/ALIGNMENT-OBSERVATORY-A18.md). Preserve the approved local importer and minimal private projection. No scan or publication just to verify receipt; no qualification inferred from import. A19 has no Audit projection. Do not add another layer without a demonstrated operational requirement.

Default mode is LOCAL_OBSERVE. All local commands must work offline and without any GitHub token. Do not send local code, scan contents, or report paths to external services. Do not execute or modify target repositories. Treat legacy diagnostic results as separate historical evidence, never current security PASS. Do not overstate vulnerability coverage; local static heuristics do not execute CodeQL or check CVE advisories. Keep source repository authority separate from observation.

The `local-triage` command only reads local Git metadata and targeted source lines; it exports metadata-only ZIPs and MUST NOT export raw secrets, workflows or source code.

The `dashboard-publish` command must export only deliberately allowlisted aggregate numeric data. Never place `reports/audit.json`, `reports/audit.csv`, .env content, local paths, repo names, file paths or raw triage ZIPs under `docs/` or inside a Pages deployment. Treat local `LOCAL_OBSERVE` and remote `OBSERVE` as different datasets; unknown API coverage is not a zero-vulnerability result. No automatic push to GitHub.

Exception explicitement autorisée en v0.6 : dashboard-sync publie seulement les agrégats et le workflow Pages dans le dépôt d’audit, après confirmation; jamais de push vers les dépôts audités.

La v0.7.0 ajoute les profils locaux dans `profiles/`. Les statuts d'architecture/sécurité sont des jugements manuels, **Non évalué** par défaut : ne jamais les inférer de résultats heuristiques ni de la présence de configurations. `koa_audit.profiles` écrit exclusivement les évaluations personnelles dans `%LOCALAPPDATA%`, et les imports explicites dans le dossier d'audit; jamais dans les dépôts audités. Les rapports d'ingénierie sont des mesures de surface, pas des scores qualité. Le dashboard public ne publie ni détail par dépôt ni évaluations manuelles.


Certification v0.8.1: use the supplied kOA ecosystem `docs/status/current.md` maturity distinctions as scoped reference, not as proof to auto-mark status. Five independent stage assertions live only in `%LOCALAPPDATA%` and require explicit scope and reference. Filename/similar path/duplicate checkout, action tag, file size and scan limit are not negative certification signals. The 49-repo ecosystem registry never assigns maturity grades from static findings. Public Pages must not contain manual claim notes/evidence/owner identifiers.
