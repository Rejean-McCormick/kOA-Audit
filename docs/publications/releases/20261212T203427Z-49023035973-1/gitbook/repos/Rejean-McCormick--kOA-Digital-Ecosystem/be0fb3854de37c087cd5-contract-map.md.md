<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/contract-map.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: ba9510b54f497512f76b7739c87b44cbc8f82351e3ad7eb1a9b0b97c4c5f7d9d -->

# Ecosystem contract map

**Status:** current ecosystem-level reference map

This page maps important **cross-owner boundaries**. It does not duplicate owner contracts.

**Additive November 2026 coordination:** [diK & Kristalizer](dik-kristalizer/README.md) supplements the legacy v6 and v10 rows below. Neither tool owns KQ/KP semantic canon or grants public release, and the v6 contract set remains frozen. The new routes are **PROPOSED / NOT QUALIFIED**, not additional certified contracts.

## Contract map

| Boundary | Producer | Contract / profile | Consumer | Authority preserved | Current state |
|---|---|---|---|---|---|
| Civic decision → governed work | Konnaxion / eThikos | `governance.decision.execute/1.0.0` via IK | Orgo | Konnaxion owns DecisionRecord; Orgo owns resulting work state | **QUALIFIED** integrated local runtime |
| Durable work impact → civic/accountability state | Orgo | `accountability.impact.publish/1.0.0` via IK | Konnaxion | Orgo owns delivery state; Konnaxion owns accepted impact/accountability state | **QUALIFIED**, including replay protections |
| Acquired corpus evidence → epistemic build | EncyKlopedia | `encyklopedia.corpus-harvest-handoff/1.0.0` + IK `kristal.build.request/2.0.0` | Da’at → Kristal | EncyKlopedia owns acquisition evidence; Kristal owns resulting Kristal State artifacts | **Frozen contract baseline** |
| Operational owner snapshot → Kristal State artifact | Orgo / Konnaxion / other owner | source-owned immutable export + provenance; Da’at mapping | Da’at → Kristal | Source owner retains live state; Kristal owns mapped Kristal State artifact | **Selective / owner-specific** |
| Kristal artifact → Univers-Cité projection | Kristal / Da’at | IK `kristal.artifact.ready/2.0.0` + `uckk.univers-cite-projection/1.0.0` | UCKK / Univers-Cité | Kristal owns Kristal State; UCKK owns rebuildable presentation/projection state | **Frozen contract baseline** |
| Kristal artifact → deployable knowledge runtime | Kristal | Runtime Pack semantics / source artifact status | kOA-Linux knowledge channel / Release Set | Kristal owns Kristal knowledge semantics; platform owns admission/compatibility | **Specified; release identity must be pinned per artifact** |
| Admitted Runtime Pack → active runtime state | kOA-Linux platform coordination | kOA-Linux artifact/release contracts | `kristal_runtime` | `kristal_runtime` owns verification/active-state/receipts | platform contract |
| Required privileged host transition | `kristal_runtime` / authorized platform flow | kOA-Linux node-local authorized operation | kOA Node Agent | Node Agent performs only the narrow privileged transition | platform-internal |
| Product surface → global presentation | owner application | Koali integration manifest + admitted descriptors | Koali Spaces | Application keeps business authority; Koali owns presentation state | owner-specific |
| kOA local publication → online UCKK | kOA Mediatheque + Publication Gateway | kOA-Linux UCKK publication package/receipt contracts | UCKK Publication Bridge / Moodle | kOA retains local source; UCKK owns accepted remote object | platform contract |
| online UCKK learning material → private local kOA | UCKK | kOA-Linux UCKK import package/receipt contracts | UCKK Import Bridge → kOA Mediatheque | UCKK provenance preserved; accepted local copy gets local authority | platform contract |
| Konnaxion reading → UCKK Assembly context | Konnaxion | optional UCKK/Konnaxion reading contract | UCKK / Moodle | Konnaxion owns reading semantics; UCKK owns Assembly decision/permissions | documented optional boundary |
| Federated authentication → local identity | OIDC IdP | OIDC profile | participating apps | IdP owns credentials/assertion; app owns local authorization | deployment-specific |

## Frozen knowledge-contract set

The preserved historical cross-repository knowledge-projection baseline is machine-readable in [`knowledge-projection-contract-set.json`](./knowledge-projection-contract-set.json). Human-readable ownership and release caveats are in [`knowledge-projection.md`](./knowledge-projection.md).

## Qualified Konnaxion ↔ Orgo path

```text
Konnaxion DecisionRecord
    → governance.decision.execute/1.0.0
    → Orgo Signal / Workflow / Case / Task
    → accountability.impact.publish/1.0.0
    → Konnaxion impact/accountability state
```

Required semantics include owner-local mutation, durable delivery, stable idempotency keys, terminal receipt handling, idempotent replay and divergent replay rejection. See [`orgo-konnaxion/index.md`](./orgo-konnaxion/index.md).

## Contract discipline

- Never infer a contract from repository proximity or shared UI.
- Pin explicit versions for conformance claims.
- Do not turn a candidate release tag into an immutable release claim until its commit is resolved.
- A projection/read model is not a second authoritative owner.

## Actionability boundary

Actionability metadata may select an automation path, but it never skips the producer/consumer contract shown in this map. An automatic Kristal action still requires the target owner's normal admission and authority checks.

## Current owner-interface reconciliation — C0 (2026-10-08)

**Scope separation:** the historical row `encyklopedia.corpus-harvest-handoff/1.0.0` above is part of the *frozen Kristal v6 / IK / UCKK knowledge projection*. Do **not** silently rename it to EncyK's newer handoff. The current EncyK source-storage producer emits `encyk.source-evidence-handoff/2.0.0` toward Médiathèque kOA (`koa.source-catalog/2.0.0`); the receiving adapter and acceptance receipts are **not yet qualified**.

| Newer/parallel boundary | Producer | Owner-defined format | Consumer | C0 status |
|---|---|---|---|---|
| Raw source evidence → durable source catalogue | EncyKlopedia 0.12.0 | `encyk.source-evidence-handoff/2.0.0` | Médiathèque kOA | **Producer defined, real receiver pending** (C6) |
| Portable v6 payload → v9 semantic state | Authoring Kit / Zoology | v6 artifact; `kristal.state/9.0` | KristalDiag / read surface generation | **Local rebuild tested; independent v10 qualification pending** (C1) |
| Local read surface → hosted copy | Authoring Kit → Manager | `kristal.github-read-surface/1.0` and `kristal.github-sync-manifest/1.0` | Bootstrap / GitHub | **Contracts documented; integrated gates pending** (C1/C2) |
| Published collection → discovery | GitHub collection | `kristal.github-collection-index/1.0` | Konstellation Light, Kompiler | **Index absent in current kristal-public snapshot** (C3/C4/C5) |
| Published, qualified surface → Explorer | `kristal-public` public release | `konstellation.light-catalog/1.0` (derived) | Konstellation Light | **Demo only, cross-repo rebuild pending** (C4) |
| Qualified surface → AI context | Kristal v10 read surface | Kompiler owner query/Context Pack contract | Kompiler | **Current-version end-to-end requalification pending** (C5) |

References: [C0 registry, versions, acceptance and gates](orchestration-c0/README.md). The C0 table **does not** update the pinned legacy `knowledge-projection-contract-set.json`, nor does it claim v10 is the replacement for every v6 integration.

## Skope and Ékole owner-boundary supplement (October 2026)

The following are **candidate or local-prototype boundaries only**; they do not change the frozen v6 contract rows above.

| Boundary | Producer | Consumer | Status / authority |
| --- | --- | --- | --- |
| Local Wikidata data → scoped working material | supported dump / Skope | Skope local UI / export | Implemented local prototype; **not** canon |
| Reviewed Skope export → acquisition/mapping | Skope working snapshot | EncyKlopedia/Médiathèque, then Da’at/Authoring Kit as adopted | **Not integrated or qualified** |
| Kristal artifacts → Ékole learning surfaces | Kristal owner | Ékole / UCKK | **Candidate;** workspaces are authoring stubs, v9/v10 E2E unqualified |
| Ékole Moodle plan → Moodle | Ékole | local_uckk candidate | Dry run only; no confirmed Moodle writes |

[Full supplement](skope-ekole/index.md). Port convention: Ékole 8765/8766 and Skope **8767**; Ékole teacher and OpsConsole still share 8766 by default.

## Kristal v10 cross-owner contract gate (2026-10-12)

The table above preserves the historical v6/IK/UCKK rows. This newer **draft v10** coordination lane is **not** a replacement of the pinned `knowledge-projection-contract-set.json`.

| Producer | Interface | Consumer | Qualification observed in supplied snapshots |
|---|---|---|---|
| Authoring Kit 3.2.4 | `kristal.github-read-surface/1.0` | Manager | Contract documented; live read/sync E2E pending |
| Manager | `kristal.github-sync-manifest/1.0` | C3, Konstellation | Runtime absent from supplied Manager snapshot; pending |
| Manager / GitHub collection | `kristal.github-collection-index/1.0` | Konstellation, Kompiler, Light | `kristal-public` index missing in supplied ZIP; BLOCKED |
| C1 / KristalDiag | `kristal.c2-prepublic-qualification/0.1-candidate` | C2 / C3 | Candidate; independent exact-input proof unverified |
| C2 / owner authorization | `kristal.c2-public-authorization/0.1-candidate` | Manager / Bootstrap / C3 | Candidate; no per-Kristal authorization inferred |
| Manager local instance inventory | **Format to be agreed bilaterally** | Konstellation fleet viewer | **PROPOSED**, not an existing confirmed contract |
| Arketype source catalogue | Design-only archetype metadata | Konstellation visual hints | **PROPOSED**, never semantics or state commitments |

**No silent upgrade:** EncyK v2→Médiathèque and frozen EncyK v1→v6 knowledge routes retain separate consumer obligations. See the [v10 contract matrix](kristal-v10-alignment/contracts-and-versions.md).

## Multilingual coordination supplement (2026-11-26)

See [owner handoffs and negative gates](multilingual/chains.md). These are documentary coordination entries, not newly qualified interfaces; historical rows and pins remain unchanged.


## Katalyse — 2026-11-30 coordination supplement

Katalyse context and return interfaces are proposed, not adopted profiles. Reuse existing owner contracts first. [C0 return loop](katalyse/README.md).

## A11 catalogue of owner references (candidate)

The machine-readable [central contract catalogue](../../inventory/contract-registry.v1.json)
indexes observed owner references without relocating or duplicating normative schemas.
See [catalogue governance](../../inventory/CONTRACT_REGISTRY_A11.md). Historical
qualifications above retain their original scope; A11 does not re-certify them.
