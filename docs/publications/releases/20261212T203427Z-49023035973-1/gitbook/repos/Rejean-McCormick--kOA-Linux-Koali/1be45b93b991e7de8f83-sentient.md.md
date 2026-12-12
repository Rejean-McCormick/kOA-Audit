<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Linux-Koali/blob/04be371aa599fa5dbfa4e52e77e60f29448e4817/docs/04-components/subsystems/sentient.md | commit: 04be371aa599fa5dbfa4e52e77e60f29448e4817 | SHA-256: f03f270345cbb2d5030d1d0f6cae29b6001b469e00c23e0f26a44d9b9e2be924 -->

<!-- KOA:DOC-META:BEGIN GENERATED
{
  "doc_id": "DOC-SUB-SENTIENT",
  "document_class": "explanatory_markdown",
  "status": "active",
  "language": "en",
  "layer": "subsystem_boundaries",
  "scope": [
    "global"
  ],
  "canonical_refs": [
    "contracts/subsystems/sentient.subsystem.json"
  ],
  "decision_ids": [],
  "requirement_ids": [],
  "lock_ids": [],
  "exception_ids": [],
  "depends_on": [],
  "tags": [
    "subsystem",
    "sentient",
    "integration-boundary"
  ]
}
KOA:DOC-META:END -->

# SenTient Subsystem Boundary

## Purpose

This page defines the kOA integration boundary for SenTient. It does not reproduce the subsystem's internal documentation.

## Official Documentation Location

The official documentation is expected at `subsystems/sentient/`.

This path is reserved for a directory junction or symbolic link. It can remain absent until the subsystem documentation is available. Windows `.lnk` shortcut files are not used.

## Role in kOA

Optional isolated research and enrichment workbench whose output remains candidate data.

## Boundary

The subsystem owns its internal domain model, workflow, state, complete API, product behavior, and user interface. kOA owns deployment, resources, trust, lifecycle, health, storage exposure, backup coordination, and declared cross-subsystem interactions.

Direct writes to another subsystem's authoritative state are prohibited. Missing capability follows the declared capability state; no undeclared substitute is activated.

## Candidate Output

SenTient output remains candidate material until an authoritative owner accepts it through a declared interface.

## Validation

The alignment check validates the reserved mount location and rejects duplicated internal catalogs. Use `--require-mounted` only when all subsystem documentation links have been installed.
