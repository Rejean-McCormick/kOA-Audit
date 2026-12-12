<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/wiki/Home | commit: 2eacb1b94e5305ce5f6937772bf1efc605b9b408 | SHA-256: 0f44fbb53be76a358dc1d6f395d89ab5ba8e92914832a402a850480da5f808fc -->

# kOA Digital Ecosystem — final-system architecture

> **Design reference, not a deployment statement.** This wiki is a reading interface for the final kOA system specification provided in the repository. The product repositories retain authority for their APIs, code, schemas, release policies and runtime states. The supplied offline source material is dated **2026-11-09**; current remote Git HEAD and production deployments have not been verified.

## Start with the final system

1. **[Final-system architecture and navigation](Final-System)** — purpose, owner boundaries, design status, and the 53-repository portfolio.
2. **[Cumulative functional architecture](Functional-Chains)** — 24 independent yet composable functional chains, from source research through knowledge publication, learning, operations, security, language, and recovery.
3. [System-wide ownership](Final-Architecture), [journeys](Final-Journeys), and [26 proposed owner boundaries](Final-Boundaries).
4. [Repository roles — 53 products and tools](Final-Portfolio) and [chain-by-chain repository coverage](Functional-05-repository-coverage).
5. [Cross-chain scenarios](Functional-04-cross-chain-compositions), [acceptance criteria](Functional-06-qualification-and-acceptance), and [code-alignment backlog](Functional-07-code-alignment-backlog).
6. **[Evidence and implementation status](Implementation-Status)** — separate from the final-system design. [Code snapshot reconciliation](Final-Snapshot-Reconciliation) specifies the offline provenance limits.

## Documentation and diagnostics hinges

The [ecosystem tooling map](Ecosystem-Tooling) explains the read-only roles of **[kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server)** (local repository documentation, wikis, RepoSurveyor profiles, provenance-aware exports) and **[kOADiag](https://github.com/Rejean-McCormick/kOADiag)** (scoped cross-repository diagnostics and evidence). Both are companion repositories, separate from the 55-entry C0 identity register and the 53-role target design. See the [repository inventory](Repository-Inventory) for the canonical scope, and consult owner evidence for qualification claims.

## Owner-governed architecture

| Function | Final-system owner or product boundary |
|---|---|
| Research and acquisition | **Skope with integrated EncyK** — noncanonical research packages and acquisition candidates |
| Source preservation | **Médiathèque** — custody of source, snapshot and representation records |
| Mapping and lexical preparation | **DaaT, diK, Kristalizer, SenTient** — proposed and reviewed handoffs, never automatic canonization |
| Canonical semantic model and authoring | **Kristal Framework and Authoring Kit** — identity/state semantics and local builds |
| Qualification and publication | Independent gates and explicitly authorized release owners; no implicit public Git writes |
| Read-oriented knowledge products | **EncyKlopedia, Konstellation, Kompiler** and other consumers — derived surfaces, not the canonical state |
| Civic decision and governed work | **Konnaxion** owns civic decisions; **Orgo** owns workflow and task execution |
| Learning and institutional views | **Ékole, UCKK, Kontexte, Kompose** and related tools within their own authorities |
| Presentation and operations | **Koali Spaces**, platform, release and node products each retain separate operational scopes |

The ecosystem is **federated**: a knowledge compilation does not grant publication permission; a civic decision does not itself execute an Orgo task; a UI does not acquire business-state authority; and an offline educational preview does not write to Moodle.

## Navigate by use case

- **Knowledge:** [FC-01 research](FC-01-research-and-acquisition) → [FC-02 source custody](FC-02-source-custody) → [FC-03 mapping](FC-03-mapping-and-lexical-preparation) → [FC-04 authoring](FC-04-semantic-authoring) → [FC-05 release](FC-05-knowledge-release) → [FC-06 consumption](FC-06-knowledge-consumption).
- **Civic operations:** [FC-07 decisions](FC-07-civic-deliberation) and [FC-08 execution](FC-08-governed-execution).
- **Education:** [FC-10 instructional design](FC-10-education-design) and [FC-11 learning delivery](FC-11-learning-delivery).
- **Platform:** [FC-14 identity](FC-14-identity-and-policy), [FC-16 lifecycle](FC-16-platform-lifecycle), [FC-24 operations and recovery](FC-24-operations-and-recovery).

[All 24 functional chains](Functional-Chains) and [deployment profiles](Functional-09-reference-deployment-profiles) allow smaller systems to operate without requiring every product simultaneously.

## Evidence and compatibility documentation

Earlier component and integration views remain available for understanding scoped contracts: [Components](Components), [Integrations](Integration), [Kristal v6 pinned lane](Integration-Kristal-v6), [C0/v10 coordination](Integration-C0-Kristal-v10), [Konnaxion–Orgo E2E](Integration-Orgo-Konnaxion), and [operations](Operations). They are **not** the organizing architecture of the final system. Read them alongside [the target ownership model](Final-Architecture) and [current implementation evidence](Implementation-Status).

The wiki pages under `Final-*`, `Functional-*` and `FC-*` are generated from canonical Markdown. [Wiki synchronization procedure](Final-System) links to the repository source; do not make independent semantic edits to generated mirror pages.
