<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/README.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: c3174dee7b489375f01135e4f92d3b994613158b40124d9d8de25907d6c5965a -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](docs/MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# kOA Digital Ecosystem

This repository documents **the intended final kOA system-of-systems architecture**: products, responsibilities, interfaces, user journeys, release and activation gates, and the code changes required to reach that design. It remains a **C0 coordination repository**, not the owner of a product’s semantic or operational state.

**Start with [the cumulative final-system functional chains](docs/target/functional-chains/README.md)**, [the final-system architecture](docs/target/README.md), [the target ownership model](docs/target/architecture.md), [all 55 repository roles](docs/target/PORTFOLIO.md), [26 target interfaces](docs/target/BOUNDARIES.md), and [the code-alignment instructions](docs/target/CODE_ALIGNMENT_INSTRUCTIONS.md), plus [the 53-snapshot reconciliation](docs/target/SNAPSHOT_RECONCILIATION.md). **Target design is not proof of deployment**; compare [the available maturity evidence](docs/status/current.md) before asserting that an integration is operational.

[November 2026 owner-branch source consolidation](docs/integration/2026-11-09-branch-consolidation.md) records nine offline deliveries covering 46 registered repositories, the missing branch 05 and still-unqualified owner handoffs. This is not a deployment status update.

**23 November 2026 documentation/code audit:** the [C0 drift register](docs/audit/2026-11-23-documentation-drift.md) distinguishes owner documentation defects, owner work in progress (diK), and release/compatibility risks. The [55-snapshot evidence ledger](docs/inventory/code-snapshots-55-2026-11-23.v1.json) is separate from the historical 53-snapshot ledger. The supplied C0 ZIP omitted `docs/target/`, but that corpus was observed on GitHub main; do not overwrite it from an incomplete offline archive. None of these observations upgrades implementation or release maturity.

**Post-overlay verification (23 November, 14:48 snapshot):** [dated reconciliation](docs/audit/2026-11-23-post-overlay-validation.md) records 22/22 matched owner-documentation files and 10/10 matched C0 files. It documents remaining link and capture gaps without closing historical findings or qualifying runtime interoperability. The Kristal Manager README follow-up is prepared separately and requires a subsequent local snapshot for confirmation.

## Control views

Use these views together:

- **System map (earlier evidence)** — dated technical view; consult the final-system design first: [`docs/1-Overview/index.md`](docs/1-Overview/index.md)
- **Authority map** — who owns each authoritative state or decision: [`docs/2-Technical-Reference/10-system/authority-map.md`](docs/2-Technical-Reference/10-system/authority-map.md)
- **Contract map** — which explicit boundaries connect owners: [`docs/2-Technical-Reference/40-integration/contract-map.md`](docs/2-Technical-Reference/40-integration/contract-map.md)
- **Maturity map** — specified vs implemented vs qualified vs integrated vs production-proven: [`docs/status/current.md`](docs/status/current.md)
- **Layer model** — conceptual classification/orientation only: [`docs/3-Layer-Model/README.md`](docs/3-Layer-Model/README.md)
- **Repository inventory** — current kOA repository perimeter: [`docs/inventory/README.md`](docs/inventory/README.md)
- **[LattiK](https://github.com/Rejean-McCormick/LattiK)** — proposed crystalline knowledge navigation and recursive complexity management; [owner boundaries and qualification gates](docs/2-Technical-Reference/40-integration/lattik/README.md) · [owner Wiki](https://github.com/Rejean-McCormick/LattiK/wiki). Registered outside the existing 55-role baseline; not a qualified integration.
- **Documentation, diagnostics and audit hinges** — **[kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server)**, **[kOADiag](https://github.com/Rejean-McCormick/kOADiag)** and **[GitHub Audit](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit)** ([public dashboard](https://rejean-mccormick.github.io/kOA-Digital-Ecosystem-GitHub-Audit/)); verified repository identities, local checkout declarations, authority boundaries, and related tools: [ecosystem tooling map](docs/inventory/ECOSYSTEM_TOOLING.md). The 55-entry C0 inventory and 53-role final-system design remain unchanged.
- **Local development ports (proposed)** — C0 [versioned registry](config/local-dev-ports.v1.json), [policy](docs/2-Technical-Reference/50-operations/local-development-ports.md) and [owner migration gates](docs/2-Technical-Reference/50-operations/owner-port-migration.md). These are target allocations, not deployed listeners.
- **diK & Kristalizer mapping** — snapshot-backed local roots and proposed lexical/authoring handoffs: [`docs/2-Technical-Reference/40-integration/dik-kristalizer/README.md`](docs/2-Technical-Reference/40-integration/dik-kristalizer/README.md)

## Public ecosystem audit

**[Open the live kOA audit dashboard](https://rejean-mccormick.github.io/kOA-Digital-Ecosystem-GitHub-Audit/)** — the independent GitHub Audit companion exposes approved aggregate observations and dated graph publications. [Audit tooling and operating evidence](docs/inventory/GITHUB_AUDIT.md) describes the local Windows audit, weekly read-only GitHub observation, publication boundary and limits. Observation is not product qualification.

## Purpose

The repository inventory identifies the repositories in the present kOA scope and their declared local roots. It is descriptive only and never authorizes Git operations.

This repository answers four questions without becoming a competing product authority:

1. Which system owns each authoritative state?
2. What crosses each system boundary, under which explicit contract/profile?
3. Which lifecycle is involved: operational workflow, epistemic compilation/recognition, release/activation, presentation, or projection?
4. What is actually implemented/qualified now versus merely specified?

## Ownership map

| System / boundary | Primary ownership |
|---|---|
| **Konnaxion** | civic/public domain state, deliberation, finalized `DecisionRecord`, civic/accountability state |
| **Orgo** | Signal, Workflow, Case, Task, IntegrationOperation, outbox and operational reconciliation |
| **Skope / integrated EncyK** | local research, source acquisition and noncanonical candidate/evidence intake |
| **Médiathèque** | durable source, snapshot and representation custody, with independent instance data |
| **EncyKlopedia** | read-only multilingual encyclopedia and public knowledge presentation |
| **Da’at** | mapping/ACL boundary into Kristal-native contracts |
| **Kristal** | referent identity semantics, Kristal State, typed valuations/coordinates/applicability, validation/recognition, Reader Policy, record-role/actionability semantics and knowledge-runtime projection semantics |
| **UCKK / Univers-Cité** | scoped consumer projections, Moodle materialization, derived glossaries, campus/learning state and institutional decisions |
| **kOA-Linux** | platform profiles, trust/policy/resources, artifact admission, release channels and Release Sets |
| **`kristal_runtime`** | Runtime Pack verification/compatibility, active Runtime Pack state, activation/rollback receipts and health |
| **kOA Node Agent** | narrow authorized node-local privileged lifecycle/activation/recovery operations |
| **Koali Spaces** | optional presentation composition, routing, shell and Space lifecycle |
| **Interaction Kernel** | versioned cross-system envelope/Profile semantics only where explicitly adopted |
| **SemantiK Architect** | faithful semantic-to-human communication planning/realization and SA↔GF boundary |
| **SemantiK Runtime Orchestrator** | RuntimeSet release sequencing, promotion/rollback and activation ordering |

## Core rules

- **One authoritative owner per state.** Hosting, transport, projection or rendering does not transfer ownership.
- **No cross-system database writes.** Receivers mutate only receiver-owned state.
- **Projection is rebuildable.** A UCKK/Univers-Cité projection does not become the Kristal canon.
- **Acquisition is not validation.** Skope/EncyK research candidates and Médiathèque-preserved source evidence do not become validated Kristal assertions merely by handoff.
- **External identifiers do not transfer authority.** Wikidata, Gutenberg, VIAF and similar identifiers remain references/providers.
- **Interaction Kernel carries contracts; it owns no participant state.** Adoption is explicit and boundary-specific.
- **Space activation is not Runtime Pack activation.** Presentation and knowledge-runtime state are separate lifecycles.
- **`accepted` is not `succeeded`.** Durable asynchronous effects require terminal reconciliation.
- **Target identity is versioned.** Strict Framework v11 namespace identities and lexical separation are the intended design; observed owner drafts require explicit compatibility checks before adoption. Preserved v6 contract identifiers remain scoped to the older lane, not the final-system default.

## Principal flows

### Civic decision → governed work

```text
Konnaxion finalized DecisionRecord
    → IK governance.decision.execute/1.0.0
    → Orgo Signal / Workflow / Case / Tasks
    → IK accountability.impact.publish/1.0.0
    → Konnaxion-owned accountability / impact state
```

### Final-system knowledge journey (target, not E2E-qualified)

```text
Skope / integrated EncyK — reviewed research and acquisition candidates
    → Médiathèque — durable source/snapshot/representation receipt
    → DaaT, diK or Kristalizer — explicit mapping/review boundary where adopted
    → Framework + Authoring Kit — canonical identity and validated local build
    → independent qualification and owner authorization
    → immutable publication / derived read surface (optional)
    → Konstellation / Kompiler / EncyKlopedia / Ekole / UCKK (read consumers)
```

These are **separate owner-governed transitions**, not a claim that one automatic pipeline exists. [Detailed inputs, receipts and gates](docs/target/journeys.md).

### Knowledge runtime activation

```text
Kristal Runtime Pack
    → kOA-Linux knowledge channel / Release Set compatibility
    → kristal_runtime verification + active-state transition
    → kOA Node Agent privileged host transition only when required
```

### Presentation composition

```text
admitted application
    → Koali Spaces manifest / runtime registration
    → Space activation / routing / presentation
```

## Public architecture consumer contract

The [public target metadata export](docs/target/public-architecture.v1.json) is generated from the canonical 24-chain/55-owner/26-boundary design by `scripts/export_public_architecture.py`. It is a **design-only read projection**, not running application state. The docs portal, Homepage and Koali Scenario Mosaic may mirror this safe metadata after independent editorial approval. [Branch-10 integration and limitations](docs/integration/BRANCH10_PUBLIC_ARCHITECTURE_2026-11-09.md).

## Wiki and documentation maintenance
### Kristal diagnostic identities

[KristalDiag](https://github.com/Rejean-McCormick/KristalDiag) is the independent Kristal conformity examiner (C1), consolidating the historical LevelUpDiag-Kristal harness from v7. LevelUpDiag-Kristal-Navigation is a distinct local read-only collection and Light navigation diagnostic, without C1 or publication authority. See the [diagnostic lifecycle and source evidence](docs/inventory/KRISTAL_DIAGNOSTICS.md).

### Local documentation and diagnostic workspaces

**[kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server)** reads owner documentation, independent wiki checkouts, proposed AI navigation, and on-demand RepoSurveyor engineering profiles. **[kOADiag](https://github.com/Rejean-McCormick/kOADiag)** examines cross-repository interfaces, declared C0 services, and scoped evidence without promoting a proof. **[GitHub Audit](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit)** observes local repository code and GitHub metadata in separate modes, with an independently published [public dashboard](https://rejean-mccormick.github.io/kOA-Digital-Ecosystem-GitHub-Audit/). All three are companion tools, **not new C0 product owners**. See the [companion inventory and hinge map](docs/inventory/ECOSYSTEM_TOOLING.md), with a separate reader [wiki tooling page](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/wiki/Ecosystem-Tooling).



The [offline v4 integration report](docs/integration/FINAL_SYSTEM_INTEGRATION_2026-11-09.md) records the central/wiki reconciliation and its limits.

The final-system corpus under [`docs/target/functional-chains/`](docs/target/functional-chains/README.md) is also exportable as **47 linked GitHub Wiki pages** without forking the source of truth. See the [wiki synchronization and publication procedure](docs/wiki/README.md) and run `python scripts/render_target_wiki.py --validate` before publishing either repository. The wiki is a second Git repository and will not update merely because the central repository changes.

The [GitHub Wiki](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/wiki) is a navigational explanation of this repository, **not a separate source of truth**. For current engineering claims, consult `docs/status/current.md` and the owner-specific contract/evidence pages. Keep dated wiki status pages as historical records; do not reinterpret the frozen Kristal v6/IK v2/UCKK lane as the latest v9/v10 release.

The 2026-10-27 documentation reconciliation is summarized in [wiki synchronization notes](docs/status/wiki-synchronization-2026-10-27.md). Remote wiki publication and current GitHub HEAD are **not verified** by the supplied ZIP snapshots.

## Start here

- [`docs/target/functional-chains/README.md`](docs/target/functional-chains/README.md) — cumulative functional system specification (24 chains, 55-repository coverage, test gates)
- [`docs/target/README.md`](docs/target/README.md) — final-system entry point
- [`docs/index.md`](docs/index.md) — technical/implementation references
- [`docs/2-Technical-Reference/40-integration/knowledge-projection.md`](docs/2-Technical-Reference/40-integration/knowledge-projection.md)
- [`docs/status/current.md`](docs/status/current.md)

## Selected first tandem deployment profile (2026-10-18)

**User decision:** the first final Konnaxion + Orgo target is a **Linux VPS with Docker and the Konnaxion Capsule Agent**. [C0 profile / owner gates](docs/2-Technical-Reference/40-integration/tandem-vps-capsule-agent/README.md) records this *target*, not a deployment authorization. Local FakePlant IK E2E is verified; Agent signed ReleaseSet admission (**Lot 1C**) and real VPS deployment remain unqualified. kOA-Linux stays an optional separate platform profile.

## C0 — Parallel integration coordination (2026-10-08)

The **frozen Kristal v6/IK v2/UCKK baseline above is preserved**; it should not be read as a claim that the current EncyKlopedia 0.12.0 handoff still emits `encyklopedia.corpus-harvest-handoff/1.0.0`. Current owner contracts and the v10 GitHub publication route are tracked separately in the [C0 coordination register](docs/2-Technical-Reference/40-integration/orchestration-c0/README.md). The new handoff `encyk.source-evidence-handoff/2.0.0` is **not yet verified against a real Médiathèque receiver**.

C0 records cross-system dependencies and evidence; each application remains authoritative for its contracts and releases. Zoology's publication automation policy requires first per-Kristal permission and mandatory independent qualification on every new revision; **the Zoology-specific authorization is not yet established**.

## New mapped applications: Skope & Ékole (Oct 2026)

- **Skope** defines a Wikidata-based Kristal working scope, using local graph extraction, branch depth controls and convergence review. It does **not** publish validated Kristal canon.
- **Ekole Core** provides the curriculum-neutral learner and teacher applications. **Ekole-Quebec** owns the Québec primary-school corpus, and **Ekole-Pastorale** owns the independent Catholic pastoral corpus. Both packs are loaded explicitly by the Core launcher. See the [education delivery chain](docs/target/functional-chains/chains/FC-11-learning-delivery.md).
- **[Atelier Images](https://github.com/Rejean-McCormick/Ekole-Atelier-Images)** supports prompt preparation, palette selection, batch generation, review, and export of illustrations for Ekole. See the [creative-assets chain](docs/target/functional-chains/chains/FC-21-creative-assets.md).

See [application ownership and maturity](docs/1-Overview/Components-Skope-and-Ekole.md), [integration boundaries](docs/2-Technical-Reference/40-integration/skope-ekole/index.md), [local ports](docs/2-Technical-Reference/40-integration/skope-ekole/local-ports.md), and [GitHub descriptions](docs/inventory/GITHUB_DESCRIPTIONS.md). These additions do not alter frozen Kristal v6 contracts or qualify new E2E handoffs.

## Konstellation Publisher — registry addition (2026-10-27)

[`Konstellation-Publisher`](https://github.com/Rejean-McCormick/Konstellation-Publisher) is recorded as a distinct public GitHub repository in the [repository inventory](docs/inventory/repositories.md) ([JSON source](docs/inventory/repositories.json)). Its Windows checkout root was reported as `C:\mycode\Konstellation\Konstellation-Publisher`, but its local `origin` has **not** been verified. The supplied `0.2.0-alpha.1` code is a local packaging/preflight candidate: **remote publication remains blocked**. See [Publisher boundaries](docs/2-Technical-Reference/40-integration/konstellation/publisher.md). Listing is not GitSink enrollment or deployment approval.

## Multilingual coordination (26 November 2026)

See the [two language working contexts and owner reconciliation](docs/2-Technical-Reference/40-integration/multilingual/README.md). This is a dated C0 evidence view, not target architecture admission, an owner contract or runtime qualification.


## Katalyse — 2026-11-30 coordination supplement

Katalyse is a stable-core appendix to Keen Konnect; see the dated C0 coordination supplement. [C0 return loop](docs/2-Technical-Reference/40-integration/katalyse/README.md).

## Klinik — medical-domain application (2026-12-02)

[Klinik](https://github.com/Rejean-McCormick/Klinik) replaces the former medical-domain application in the active 55-owner inventory. It is designed for cumulative private patient overlays, logical and probabilistic pruning, and Konstellation visualization. Kristal Pathologie belongs to the public Kristal collection and is an intended read-only reference. See the [Klinik wiki](https://github.com/Rejean-McCormick/Klinik/wiki) and [repository transition](docs/inventory/KLINIK_TRANSITION.md). Integration and clinical qualification remain pending.

## Current kOADiag companion workflow

See [kOADiag operations (6.0.3/A14–A15)](docs/inventory/KOADIAG_OPERATIONS.md) for the current local-first alignment and contract discovery workflow. The owner registry and qualification boundaries remain unchanged.
