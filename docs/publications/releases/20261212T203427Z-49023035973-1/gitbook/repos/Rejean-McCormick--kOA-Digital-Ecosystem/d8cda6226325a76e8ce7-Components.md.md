<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/1-Overview/Components.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: 9791c707ee5eaa417428143e9f4679153ef2795457ce2d1fd5718ea867c5fec9 -->

# Components and systems

| System / boundary | Owns | Does not own |
|---|---|---|
| **Konnaxion** | civic/public state, DecisionRecord, readings, product state | Orgo work state, Kristal State, Runtime Pack active state |
| **Orgo** | Signal, Workflow, Case, Task, IntegrationOperation, outbox/reconciliation | Konnaxion civic outcomes, Kristal recognition, host privilege |
| **EncyKlopedia** | source discovery/acquisition, provider resolution, immutable evidence and corpus-harvest handoff | epistemic validation/recognition, Moodle projections |
| **Da’at** | external integration, mapping and ACL; IK on its internal face | participant state, Kristal core semantics/authority |
| **Kristal** | Referent Registry semantics, Kristal State, valuations/coordinates/applicability, validation/recognition, Reader Policy, record-role/actionability semantics, derived knowledge-runtime semantics | source acquisition, platform Release Set, Moodle materialization |
| **UCKK / Univers-Cité** | scoped consumer projections, Moodle/campus state, derived glossary/media presentation, local Assembly decisions | Kristal assertions/referent authority, Konnaxion civic state, host privilege |
| **kOA-Linux** | platform profiles, trust/policy/resources, artifact admission, release channels, lifecycle contracts | subsystem business semantics |
| **`kristal_runtime`** | Runtime Pack verification/compatibility state, active Runtime Pack record, activation/rollback receipts, runtime health | governance policy, resource scheduling, host privilege, workflow state |
| **kOA Node Agent** | narrow node-local privileged lifecycle/activation/recovery operations | release authority, epistemic authority, business authority |
| **Koali Spaces** | optional presentation composition, routing, shell, Space activation and admitted surfaces | product business authority, Kristal authority, host privilege |
| **Interaction Kernel** | internal interaction envelopes/Profile/reliability semantics where adopted | participant state; universal transport authority |
| **SemantiK Architect** | language planning/realization, SA↔GF contract, RuntimeSet/capability/conformance semantics | civic/workflow/epistemic authority |
| **SemantiK Runtime Orchestrator** | RuntimeSet release sequencing, promotion/rollback and activation ordering | grammar, SA semantics, diagnostic truth |
| **SenTient** | candidate extraction/resolution/reconciliation | reference recognition or activation authority |

## No global control plane

No system automatically controls every ecosystem transition. Acquisition, workflow, epistemic state, consumer projection, release coordination, Runtime Pack active state, privileged host operations and presentation state remain separate ownership domains.

## kOA-Linux composition

kOA-Linux is the operational composition root for selected profiles. Independent applications remain removable and independently authoritative. Hosting a subsystem does not transfer its domain authority to kOA-Linux.

## Additional mapped applications (not core authority owners)

| **Skope** | Local Wikidata selection/scope recipe and noncanonical working export | Kristal epistemic authority, EncyKlopedia source-custody authority, platform admission |
| **Ékole** | Pedagogical authoring, catalogue, learner/teacher/operations local surfaces and derived projections | Kristal v9/v10 qualification, global source acquisition, live Moodle authority without an explicit bridge |

For evidence, local port overlap and candidate handoffs see [Skope & Ékole](Components-Skope-and-Ekole.md).

### LattiK (proposed, additional repository)

[LattiK](https://github.com/Rejean-McCormick/LattiK) derives sparse, recursive navigation maps from observed relationships. It does not own source acquisition, canonical assertions, proof, or publication. EncyK is the first intended consumer; later Kristal navigation is a separate use case. See [coordination and qualification gates](../2-Technical-Reference/40-integration/lattik/README.md).


## Katalyse — 2026-11-30 coordination supplement

Katalyse owns specialized working execution and candidate consolidation, not Keen Konnect project state, canonical artifact admission or reference publication. [C0 return loop](../2-Technical-Reference/40-integration/katalyse/README.md).

## A19.2 — Internal interaction scope (2026-12-03)

C0 coordinates architecture and existing registries. Interaction Kernel is the shared
internal interaction infrastructure where a versioned inter-component exchange is
needed; it is not a universal transport or mandatory proxy. Daat is the external
integration infrastructure, hosted within kOA, and uses the appropriate IK contracts
on its internal face. Both retain autonomous repositories, owner contracts and
release cycles. No new registry, submodule or orchestration service is introduced.

The historical EncyKlopedia → Daat → Kristal path remains documented as a historical
lane, not a current internal qualification obligation. The operator has decided to
defer the two historical required relations pending actual external integration.
Apply this decision explicitly in the existing local boundary review (DEFERRED,
required unset); preserve the previous registry and reports. Do not defer other
relations by name or infer a replacement route.

The Framework 11.0.0-draft.4 and Integration Pack 0.3.0-alpha.1 snapshots match all
13 entries of the Pack's Framework pin. The existing read-view tool and its local
fixtures passed 13 tests (seven exercise the supplied Framework). This is local
source compatibility evidence, not a deployment or release claim. EncyK V9
9.0.0-dev.6 contains a private `encyk.v9.private-projection/1` export with Kristal
partner intent and 11 matching vendored Framework v11 schemas. Its native
acquisition produces private DRAFT assertions; it does not grant canonical
admission or publication. No Pack read-view consumer or Kristal admission adapter
is established by this V9 archive. Earlier EncyK read-only preflight evidence
must not be transferred to V9. Wait for the V9 owner to stabilize the intended
interface, then test the exact producer and consumer. Do not invent IK profiles
or insert Daat into a wholly internal native handoff.

The internal priority remains the reviewed Konnaxion–Orgo IK roundtrip. Recompute
A18 and A19 after any boundary decision; prior reports remain historical. The
product version stays 6.0.3; neither an internal nor a global qualification is
asserted.
