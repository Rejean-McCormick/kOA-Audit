<!-- Frozen source: https://github.com/Rejean-McCormick/Konstellation/blob/5c4e05b44d22395ebbceee22a785825b87c59c15/docs/FINAL_SYSTEM_BRANCH03.md | commit: 5c4e05b44d22395ebbceee22a785825b87c59c15 | SHA-256: a6b4c34d90a50e5e30c7e75b24acb1d9d47519f3f254e01c2032a534b41f1bac -->

# Branch 03 — Final-system release, distribution and exploration

**Document class:** `TARGET_DESIGN` + bounded `SOURCE_OBSERVED` checks, 2026-11-09. **Not** a claim of production deployment or approved publication. This document coordinates FC-05/06/18/19 while the owning repository retains authority for its code, contracts and decisions.

## End-to-end functional chain

```text
Owner-controlled local Kristal workspace / candidate
    → Manager: instance inventory and scoped staging, no implicit public write
    → KristalDiag: independent, exact-input diagnostic verdict
    → Actual content owner: separate permission to disclose selected bytes
    → C2/C3 gate and authorized publisher: immutable public collection receipt
    → readers: Konstellation, Konstellation Light (verified derived views)

Alternative private/offline path:
    approved local read-surface projection → Kontainer integrity/encryption
        → explicitly authorized offline reader/import (no publication)

Konstellation Publisher: CODE-ONLY local bundle and simulated rollback;
        NOT a live publisher until independently qualified/authorized.
```

**Key boundaries:** a local Kit build is not C1 qualification; a diagnostic verdict is not C2 owner consent; C3 byte integrity is not permission to publish; a Git commit is not content authorization; a transport hash is not semantic truth; a reader import is not activation; local rehearsals are not observed VPS deployments. All public disclosures require review before any remote Git staging/push.

**Relevant exact existing contracts:** `kristal.github-read-surface/1.0`, `kristal.github-sync-manifest/1.0`, `kristal.github-collection-index/1.0`, and local product-specific schemas when accepted. These are observed profile IDs, not a declaration that Framework v10 and v11 are intercompatible. Framework v11/Kit v4 qualification remains a separate cross-branch decision.

## Repository responsibility and target handoff

**Sole responsibility:** adaptive navigation and authorized derived read interfaces. Neither a semantic authority nor publication/activation service.

**Current implementation evidence:** the full reader contains v6 normalized-pack, local v9/v10 and isolated optional Framework v11 preview paths. `server/integrations/manager-adapter.mjs` accepts a bounded manager inventory with separate access policy; the `/v11` preview requires independently pinned Framework and Integration Pack copies.

**Target interfaces:** authorizes read scopes independently for each reader profile, imports approved release/surface digests and displays semantic IDs and locale fallback without rewriting owner data. Konstellation Light is a separate, more constrained static reader.

**Acceptance:** explicit selected Kristal, no arbitrary private workspace scans, correct principal/policy filtering, stale and invalid read views denied, stable provenance across locales, independent offline/online reader behavior.

**Snapshot constraints:** this archive has no `package-lock.json` and no installed `ajv`/other npm dependencies; Node 22 here is below the documented >=24.15 target, so only dependency-free targeted tests were executable. Do not create a fictitious lockfile to bypass Publisher safety.

## Cross-repository owner work still pending

- Agree exact qualified Framework/Kit/release profile and visibility classification, including v11 read-projection compatibility where adopted.
- Define producer and consumer revision pins and run the same accepted/denied fixtures at both endpoints before calling a boundary qualified.
- Keep public Git and Pages writes blocked until legitimate owners independently approve exact data/audience, proof issuers are verified, and rollback has real deployment evidence.
- The cross-repository synthetic C3→Light test lives in the branch-level integration bundle; it proves integrity and format compatibility for one fixture **only**, not real publication or full reader compatibility.

## Coordination

This repository is one of the **seven** Branch 03 owner repositories. The central `kOA-Digital-Ecosystem` FC-05/06/18/19 pages are architectural intent and cannot replace owner normative code/contracts. See branch-level `HANDOFF.md` and `BRANCH_REPORT.md` supplied alongside the updated archives.
