<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion/blob/9a06efa4d85332604a41e69646da74e82a3bfda0/docs/Technical-Reference/CONTRACTS.txt | commit: 9a06efa4d85332604a41e69646da74e82a3bfda0 | SHA-256: b6cc01f339c5999ef8330fcdfa17d5f8f8cc9da6b457718868bdda0e730d41dc -->

KONNAXION — ACTIVE CONTRACT SURFACES
====================================

1. GENERAL

Konnaxion is a REST-oriented Django/DRF backend with a Next.js App Router frontend.
The central API prefix is /api/.

Cross-domain rules:
- callers use APIs/services, not direct cross-domain database writes;
- source facts and derived readings remain distinct;
- clients must not submit a derived weight as if it were a source fact;
- errors and access decisions must remain explicit.

2. ETHIKOS

Primary API family:
- /api/ethikos/topics/
- /api/ethikos/stances/
- /api/ethikos/arguments/
- /api/ethikos/categories/ when registered
- /api/ethikos/argument-sources/ when registered
- /api/ethikos/argument-impact-votes/ when registered
- /api/ethikos/argument-suggestions/ when registered
- /api/ethikos/discussion-participant-roles/ when registered
- /api/ethikos/discussion-visibility-settings/ when registered

Compatibility UI-facing aliases remain available under /api/deliberate/ and
/api/deliberate/elite/ in the current code. They do not create another owner.

Core source state:
- EthikosTopic
- EthikosStance
- EthikosArgument
- EthikosCategory
- ArgumentSource
- ArgumentImpactVote
- ArgumentSuggestion
- DiscussionParticipantRole
- DiscussionVisibilitySetting

3. EKOH

API family:
- GET /api/v1/ekoh/profile/<uid>/

EkoH profile disclosure is controlled by both identity confidentiality and
rating-access policy. Those policies are independent and must be evaluated
server-side.

Canonical owner package:
- konnaxion.ekoh

4. SMART VOTE

API family:
- POST /api/v1/smart-vote/cast/
- GET /api/v1/smart-vote/readings/ethikos-topic/<topic_id>/

The ethiKos reading endpoint returns:
- target identity;
- Smart Vote consultation identity;
- baseline reading;
- one or more declared derived readings;
- lens_hash;
- snapshot_ref when EkoH context is used;
- computed_at;
- result payload.

For ethiKos-bound readings, Smart Vote reads EthikosStance as source state and
does not mutate it.

5. KEENKONNECT

Canonical API families include:
- /api/keenkonnect/projects/
- /api/keenkonnect/resources/
- /api/keenkonnect/tasks/
- /api/keenkonnect/messages/
- /api/keenkonnect/teams/
- /api/keenkonnect/ratings/
- /api/keenkonnect/tags/

6. KONNECTED

Canonical API families include:
- /api/konnected/resources/
- /api/konnected/offline-packages/ when registered
- /api/konnected/certifications/paths/
- /api/konnected/certifications/evaluations/
- /api/konnected/certifications/peer-validations/
- /api/konnected/portfolios/
- /api/konnected/certifications/exam-attempts/

7. KREATIVE

Canonical API families include:
- /api/kreative/artworks/
- /api/kreative/galleries/
- /api/kreative/collab-sessions/
- /api/kreative/traditions/
- /api/kreative/tags/

8. KONTROL / REPORTING / TEAMBUILDER

The current code exposes Konnaxion administration/reporting routes and a
TeamBuilder API/application. These remain Konnaxion-owned application surfaces.

9. EXTERNAL SYSTEMS / INTERACTION KERNEL

The current Konnaxion documentation snapshot does not establish an active
IK-conformant Orgo, Kristal or SemantiK Architect adapter as qualified. Do not
invent direct API paths for them.

Interaction Kernel (IK) is the distributed interoperability protocol, not a
central service or shared database owner. Target Konnaxion/Orgo profiles are:
- Konnaxion -> Orgo: governance.decision.execute/1.0.0
- Orgo -> Konnaxion: accountability.impact.publish/1.0.0

The target Konnaxion handoff to Orgo uses an immutable/read-model DecisionRecord.
Decision publication does not itself imply execution. No Case<->Topic or
Task<->Consultation identity is permitted.

The supplied IK migration material references a legacy/existing orgo_bridge_* J30
surface and OrgoImpactPublication. Verify that surface in executable code before
describing it as current IK-conformant behavior.

All external boundaries must use explicit contracts and must not share internal
tables as the integration mechanism.
