<!-- Frozen source: https://github.com/Rejean-McCormick/Konstellation/blob/5c4e05b44d22395ebbceee22a785825b87c59c15/docs/DOCS-MANIFEST.md | commit: 5c4e05b44d22395ebbceee22a785825b87c59c15 | SHA-256: 179b5f77524f57979d99da044aab4da8921de298e469f7d2ec11b4ad05b17705 -->

# Manifeste documentaire

Ce manifeste classe les documents du repo selon leur rôle.

## Normatifs pour la cible 1.0

- `00-decisions.md`
- `01-architecture.md`
- `02-query-model.md`
- `03-navigation.md`
- `04-knowledge-semantics.md`
- `05-execution.md`
- `06-integrations.md`
- `07-delivery-plan.md`
- `08-migration.md`
- `09-source-audit.md`
- `10-validation-report.md`
- `15-adaptive-navigation.md`
- `16-kristal-v6-alignment.md`
- `17-renderer-registry.md`
- `18-performance-scalability.md`
- `19-security.md`
- `20-observability.md`
- `21-testing-golden-corpus.md`
- `22-deployment.md`
- `23-extension-guide.md`
- `24-api-contracts.md`
- `25-release-1.0.md`
- `26-glossary.md`
- `27-behavior-by-kristal.md`
- `28-anti-patterns.md`
- `29-reference-sequences.md`

## Normatif pour l'état réel du code

- `IMPLEMENTATION.md`
- `VALIDATION-v1.0-RC.md`
- les JSON Schemas dans `../contracts/`
- `package.json`

En cas de divergence entre la cible 1.0 et le code actuel, `IMPLEMENTATION.md` doit la signaler.

## Current optional integration (experimental, not normative Framework authority)

- `34-v11-local-reader.md` — **current English operational guide** for the separate Framework v11 local-only preview (`/v11`); no per-assertion ACL or publication qualification.
- `VALIDATION_V11_LOCAL_PREVIEW_2026-10-27.md` — **dated historical validation evidence** for targeted v11 checks with external repos; not evidence that the release gates passed.

The main documentation index `README.md` is in English and links to these pages. The v11 preview does **not** supersede the Framework v10/v9 state contracts for the traditional reader.

## Guides opérationnels

- `IMPORT.md`
- `INTEGRATIONS.md`
- `OPERATIONS.md`
- `guides/USER.md`
- `guides/INTEGRATOR.md`
- `guides/DEVELOPER.md`
- `guides/OPERATOR.md`
- `runbooks/README.md`
- `runbooks/STARTUP.md`
- `runbooks/ROLLBACK.md`
- `runbooks/BACKUP-RESTORE.md`
- `runbooks/THREAT-MODEL.md`
- `runbooks/INCIDENT.md`
- `runbooks/UPGRADE.md`

## ADRs

Les ADRs figent les décisions déjà acceptées et prévalent sur un texte descriptif contradictoire jusqu'à remplacement explicite par un nouvel ADR.

## Exemples de domaine

- `11-astrolabe.md`
- `12-biblical-graph.md`
- `14-theophile-enrichment.md`

Ils illustrent la plateforme mais ne définissent pas son architecture universelle.

## Historique

- `DESIGN-v0.2-README.md`
- `VALIDATION-v0.3.md`
- `VALIDATION-v0.4.md`
- `VALIDATION-v0.5.md`
- `VALIDATION-v0.6.md`
- `VALIDATION-v0.7.md`

Ces fichiers ne doivent pas être utilisés pour déduire l'état courant lorsqu'un document plus récent existe.

## Proposition de conception — Koreograph (26 novembre 2026)

- [koreograph/README.md](koreograph/README.md) et documents associés : spécification proposée v0.2 (thèmes, marque #1E6864, production, narration, caméra et QA), non normative pour Konstellation 1.0. Les schemas et exemples du dossier sont des drafts documentaires, non des contrats de production. La tranche expérimentale est décrite dans le [guide 0.1.0](koreograph/22-implementation-v0.1.md) ; aucune qualification de release n’est revendiquée. Les contrats et ADRs existants prévalent.

## Règle de maintenance

Toute modification de contrat, affordance, recette, renderer ou invariant doit mettre à jour :

1. le schéma ou le code concerné ;
2. le document normatif correspondant ;
3. `IMPLEMENTATION.md` si le statut change ;
4. un ADR si la décision est structurante ;
5. les golden tests ;
6. `CHANGELOG.md`.
