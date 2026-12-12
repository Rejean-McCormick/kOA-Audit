<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal/wiki/Orgo-and-Result-Return | commit: ce7bf859c2d59e5b7b4302e741120a305d415d60 | SHA-256: 0ab0da9eeb3f5a82e68586ede21f4360ac73e5fcb8d351d9fcc03913f8add590 -->

# Orgo, tasks and result return

| Participant | Responsibility |
|---|---|
| MediKristal | Owns the episode, assessed facts, revision of an authorized exam request, admission of results and the subsequent decision. |
| Orgo | Owns operational work. Task creation, assignment, status and receipts belong to the task system. |
| Result producer | Owns the source result, its version and the status of its validation. |
| Hospital Ops | Holds the versioned procedure and its applicability and review evidence. Its procedures are separate from individual episodes. |
| Interaction Kernel | Can transport versioned messages and references after the participants adopt an exact profile. |

## What 2.2 exercises locally

MediKristal writes the request and its send intent in one transaction. Its worker consumes the queued intent with an inbox claim and the local Orgo double records a receipt. An interrupted transaction can be retried without recording a second receipt for the same intent. Finishing the simulated task changes its operational state. Submitting the linked result is a separate action that starts a new assessment. An authorized correction retains previous versions and can flag a signed decision for review.

## What a real integration needs

The Orgo snapshot shows general task endpoints and a limited set of admitted Interaction Kernel profiles. The MediKristal task and result round trip still needs an agreed mapping and interoperability test. The target exchange uses an opaque request reference, request revision, tenant scope, correlation and idempotency identity. Result admission additionally checks the producer, result identity and version, relationship to the original request and required units or provenance. Task messages should carry only the minimum information needed for operational work.

A timeout with an uncertain outcome calls for reconciliation before a new effect is attempted. An identical version is deduplicated, a conflicting version is flagged, and a result that cannot be matched stays outside evaluation until resolved. Acceptance, task completion and clinical-result admission are tracked separately.

[Release status](Release-2.2-and-Windows) · [Protocol decisions](Protocols-and-Clinical-Logic)
