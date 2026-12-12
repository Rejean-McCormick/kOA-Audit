<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/1-Overview/Integration.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: bbca1881331c13c2bc26e1b21e178b930ef4f4bbee25aa1e5b65f36fde7b1939 -->

# Integration

kOA integrations preserve owner boundaries and use explicit versioned contracts.

## Historical pinned integration layers (v6 lane)

- **Owner contracts** remain authoritative inside each product/platform.
- **Interaction Kernel** carries selected cross-system envelopes/Profiles only where explicitly adopted.
- **EncyKlopedia** hands off immutable acquisition evidence and referent candidates through `encyklopedia.corpus-harvest-handoff/1.0.0`.
- **Da’at** maps acquisition/operational inputs into Kristal-native contracts without taking source or Kristal authority.
- **Kristal** owns referent identity semantics and Kristal v6 knowledge/state artifacts; the active baseline is Standard `6.0.0` + Referent Registry `1.0.0`.
- **UCKK / Univers-Cité** consumes pinned Kristal artifacts through `uckk.univers-cite-projection/1.0.0`; Moodle/glossary/media views are rebuildable projections.
- **kOA-Linux Release Sets** coordinate compatible platform artifact versions across release channels.
- **Koali Spaces** composes presentation surfaces without taking product authority.
- **UCKK interchange with kOA-Linux** remains directional (`publish_to_uckk`, `import_from_uckk`) and does not create a shared database.
- **SemantiK / GF release integration** uses owner-preserving external contracts; sequencing does not transfer grammar, semantics or diagnostic authority.

## Key non-confusions

```text
source acquisition            ≠ knowledge validation
referent candidate            ≠ authority-recognized referent
Kristal artifact              ≠ UCKK projection state
IK Profile                    ≠ kOA-Linux internal contract unless adopted
Release Set                   ≠ Kristal validation/recognition
Space activation              ≠ Runtime Pack activation
kOA Node Agent operation      ≠ active Runtime Pack ownership
UCKK import/publication       ≠ shared database or background sync
SemantiK release sequencing   ≠ ownership of GF/SA semantics
```

See the [contract map](../2-Technical-Reference/40-integration/contract-map.md) and [knowledge projection boundary](../2-Technical-Reference/40-integration/knowledge-projection.md).

## v6 actionability rule

Kristal may describe actionability, but an `automatic` classification is not cross-system execution authority. Automation still crosses the explicit owner contract and admission boundary.

## Skope and Ékole

Skope supplies a **noncanonical** Wikidata scope/snapshot that may *eventually* enter governed acquisition/mapping before Kristal compilation. Ékole is a pedagogical **consumer/projection** over authoring workspaces, with candidate Moodle plans only. No direct Skope→Ékole link, automatic publishing, or new IK Profile is claimed. [Read the candidate handoff map](../2-Technical-Reference/40-integration/skope-ekole/index.md).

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
