<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/wiki/Ecosystem-Tooling | commit: 2eacb1b94e5305ce5f6937772bf1efc605b9b408 | SHA-256: 725fb83f50667b13cb66b8543c8e1212cd75d8a86e755e2a4ff6a9efa781b157 -->

# Key ecosystem repositories — documentation and diagnostics

> **Navigation only.** This wiki page summarizes two verified GitHub repository identities. The [central source inventory](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/main/docs/inventory/companion-tools.v1.json) and [authority map](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/main/docs/2-Technical-Reference/10-system/authority-map.md) remain primary references. Repository existence does not prove deployment, owner acceptance, or readiness.

## Companion repositories

| Repository | GitHub source | Role | Authority limit |
|---|---|---|---|
| **kOA Doc Server** | [Rejean-McCormick/kOA-Doc-Server](https://github.com/Rejean-McCormick/kOA-Doc-Server) | Local-first browser for owner docs, separate wiki checkouts, AI documentation and RepoSurveyor profiles; provenance-aware ZIP export | Read/export UI only; no automatic certification, publishing, or owner promotion |
| **kOADiag** | [Rejean-McCormick/kOADiag](https://github.com/Rejean-McCormick/kOADiag) | Scoped cross-repository boundary, API/event, C0 port, Interaction Kernel and E2E-evidence diagnostics | Observation and explicitly approved isolated tests; no blanket production qualification |

These are **supplementary hinge tools**, not additions to the frozen 55-entry C0 canonical identity register or the 53-role target portfolio. Their GitHub repository identities were verified on 2026-11-22; exact local Git `origin` values, HEAD revisions, and deployment status were not verified by that lookup.

## Reading and evidence chain

```text
kOA Digital Ecosystem (C0 architecture, scope, owner boundaries)
    |                                         |
    | declared repository identities          | declared interfaces / evidence
    v                                         v
kOA Doc Server                            kOADiag
    |                                         |
    +-- owner repository documents             +-- scoped diagnostic reports
    +-- separate wiki checkouts                 +-- IK / port / E2E observations
    +-- RepoSurveyor engineering profiles       +-- optional private audit handoff
    +-- provenance-aware documentation ZIPs

Kompiler: independent semantic Context Pack compiler
initkoa-docs: independent public MkDocs documentation portal
GitHub Audit: independent dated public audit snapshot reader
```

## Recommended route

1. Begin with the [final-system architecture](Final-System) and [repository inventory](Repository-Inventory).
2. Read the [central companion registry](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/main/docs/inventory/companion-tools.v1.json) and [tooling boundaries](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/main/docs/inventory/ECOSYSTEM_TOOLING.md).
3. Use [kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server) to navigate source documents and RepoSurveyor reports; verify freshness against each owner checkout.
4. Use [kOADiag](https://github.com/Rejean-McCormick/kOADiag) to review bounded observations and test evidence. Check actual scope, timestamp, provenance, and missing checks before drawing conclusions.
5. Refer to [implementation status](Implementation-Status), owner-supplied evidence, and manually pinned GitHub Audit snapshots for any qualification or publication claim.

**No implicit actions:** Doc Server does not run kOADiag as a certification engine; kOADiag does not publish documentation or promote historic proofs. Wiki edits do not update the central repository automatically.
