<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion/blob/9a06efa4d85332604a41e69646da74e82a3bfda0/docs/Technical-Reference/CODE_ALIGNMENT_NOTES.md | commit: 9a06efa4d85332604a41e69646da74e82a3bfda0 | SHA-256: 2e8c44433dc66f2ea3a6792f78cba596377da29737945ce125080c5522b8873c -->

# Konnaxion — Code Alignment Notes

## Purpose

This note identifies code areas that should be changed so the implementation matches the current Konnaxion architecture. It is an architecture/code-alignment ledger, not a release-status report. Current executable qualification evidence is recorded in `QUALIFICATION_STATUS.md`.


## 0. Universe / World engine ownership — resolved boundary

The former duplicated `backend/konnaxion/worlds/` implementation and copied canonical Worlds documentation are not valid Konnaxion owners. Canonical ownership is the sibling `Konnaxion_Worlds` package.

Konnaxion retains only host adapters/navigation. `scripts/check_worlds_ownership.py` is the executable anti-drift guard and MUST stay green. If Universe/World engine behavior changes, modify the sibling package/spec first; do not reintroduce a local fork to solve an integration problem.

## 1. Canonical EkoH taxonomy reference

### `backend/konnaxion/ethikos/models.py`

`EthikosTopic.expertise_category` currently references:

```text
kollective_intelligence.ExpertiseCategory
```

Canonical taxonomy is now:

```text
ekoh.ExpertiseCategory
```

The relation and its data migration should be moved to the EkoH-owned taxonomy. New code should not introduce another expertise taxonomy.

### ISCED-F 2013 EkoH profile

The canonical `ekoh.ExpertiseCategory` hierarchy is backed by `backend/konnaxion/ekoh/fixtures/isced_f_2013.json`. The default EkoH profile is **10 broad (`01`–`10`) / 26 substantive narrow / 77 substantive detailed = 113 categories**. It intentionally excludes generic field `00` and special catch-all/unknown coding categories from default expertise scoring.

Do not reintroduce an ad-hoc “ISO-based” flat domain list. Official ISCED-F codes/labels are stable identifiers; EkoH scores and Smart Vote relevance remain separate semantics. See `EkoH Smart Vote/EkoH - Expertise Taxonomy (ISCED-F 2013).md`.

## 2. Remove active canonical dependence on `kollective_intelligence`

### `backend/config/settings/base.py`

`konnaxion.kollective_intelligence` is still installed as an active local app.

### `backend/config/api_router.py`

The central router still exposes optional:

```text
/api/kollective/votes/
/api/kollective/vote-results/
```

### `backend/konnaxion/kollective_intelligence/*`

The package itself states that canonical EkoH and Smart Vote ownership has moved elsewhere. Active features should therefore resolve to `konnaxion.ekoh` and `konnaxion.smart_vote` rather than this compatibility package.

Do not delete migrations blindly; the desired final runtime state is simply that this package no longer acts as a canonical service/API owner.

## 3. Konsensus frontend still uses the non-canonical vote API

### `frontend/modules/konsensus/hooks/usePoll.ts`

Reads:

```text
kollective/votes/
```

### `frontend/modules/konsensus/pages/PollPage.tsx`

Posts to the same route and currently sends:

```text
raw_value
weighted_value
```

The client must not supply an authoritative `weighted_value`.

Align this surface to the proper source-ballot contract and, when needed, request a Smart Vote reading separately.

## 4. Smart Vote stores derived weight on the ballot row

### `backend/konnaxion/smart_vote/serializers/ballot.py`

`BallotSerializer.create()` computes `get_weight(...)` during cast and persists `raw_value * weight` into `Vote.weighted_value`.

### `backend/konnaxion/smart_vote/models/core.py`

`Vote` contains `weighted_value`; `VoteResult` contains `sum_weighted_value`.

### `backend/konnaxion/smart_vote/tasks/aggregator.py`

The aggregator sums persisted weighted values into `VoteResult`.

These paths should be changed so that:

```text
source ballot
≠ derived reading weight
≠ derived aggregate
```

If Smart Vote retains a native ballot store, store the source event independently and materialize a derived reading with explicit lens/version/snapshot metadata.

## 5. Preserve the good ethiKos reading path

### `backend/konnaxion/smart_vote/services/reading_service.py`

This path is already strongly aligned:

- reads `EthikosStance` without mutating it;
- uses explicit `SourceConsultationBinding`;
- keeps baseline separate;
- hashes lens configuration;
- hashes EkoH contextual inputs;
- honors advisory-only exclusions without deleting source participation;
- filters participant detail through EkoH rating access.

Do not collapse this boundary into ballot-level `weighted_value` state.

## 6. Persist/recover snapshot inputs for durable published readings

### `backend/konnaxion/smart_vote/services/reading_service.py`

The current endpoint computes `snapshot_ref` from an in-memory payload but no persisted snapshot artifact is evidenced in the inspected code.

If readings are exposed as durable/published results, add a recoverable snapshot/materialized-reading boundary so the exact inputs behind `snapshot_ref` can be replayed.

An on-demand current-state reading can remain ephemeral, but it should be described as such.

## 7. Validate consultation relevance vectors

### `backend/konnaxion/smart_vote/models/consultation_relevance.py`

The model stores per-domain weights but does not itself demonstrate an invariant that the complete vector is normalized.

Add boundary/service validation for the selected lens policy, including non-negative values and the required sum/normalization rule.

## 8. Remove global voting-power semantics from EkoH UI

### `frontend/app/ekoh/voting-influence/current-voting-weight/page.tsx`

The current page uses simulated values and says a user's EkoH reputation gives a global Smart Vote influence percentage.

That conflicts with the contextual model.

Replace it with one of:

- domain expertise display;
- consultation-specific expertise alignment;
- a declared Smart Vote reading weight tied to a specific lens/consultation;
- educational explanation that no universal voting weight exists.

Never display a universal `Smart Vote Weight` derived only from the person.

## 9. Update stale code comments around reading availability

### `frontend/services/decide.ts`

The implementation already calls:

```text
/api/v1/smart-vote/readings/ethikos-topic/<id>/
```

Update the surrounding comments/documentation to match the active API while retaining the rule: never fabricate a reading from baseline.

## 10. Pulse/analytics should stop depending on compatibility vote rows

Current frontend analytics code reads `kollective/votes/` in Pulse calculations. Move those reads to the canonical source/event contract appropriate to the metric being displayed.

Do not mix ethiKos stances, Smart Vote ballots and Smart Vote derived readings into one untyped participation counter.

## 11. Use domain names in active code comments and API documentation

Active router/admin comments and API documentation should name the actual domain responsibility (`structured deliberation`, `argument source`, `argument impact`, etc.). Database migration filenames do not need cosmetic rewriting.

## 12. External ecosystem boundaries / Interaction Kernel

The current Konnaxion documentation snapshot does not establish an active **IK-conformant** adapter for Orgo, Kristal or SemantiK Architect as qualified. The supplied IK migration material references an existing/historical `orgo_bridge_*` J30 implementation and `OrgoImpactPublication`; verify that surface in executable code before treating it as current.

Use dedicated boundary packages/adapters rather than importing another system's internal models.

### Orgo boundary

Target profiles:
- `governance.decision.execute/1.0.0` for Konnaxion `DecisionRecord` → Orgo execution intent;
- `accountability.impact.publish/1.0.0` for Orgo accountability/impact → Konnaxion.

Require explicit envelope/profile validation, correlation, idempotency and durable delivery semantics. No Case↔Topic or Task↔Consultation identity.

### Kristal boundary

Only add when a concrete Kristal artifact use case exists. Preserve Kristal epistemic metadata and do not take ownership of kOA-Linux local activation.

When implemented, prefer a local-commit/outbox adapter rather than synchronous dual writes. The adapter should:

- snapshot/reference Konnaxion-owned source state without exposing direct table mutation;
- emit the applicable IK Kristal profile toward Da’at;
- persist correlation/idempotency metadata and returned `ArtifactRef`/receipt locally;
- keep Kristal Exchange data and Runtime Pack query databases outside Konnaxion's canonical domain tables;
- treat Runtime Pack SQLite/Parquet/index structures as derived/read-only materializations;
- make retries safe without requiring rollback of a valid Konnaxion civic transaction.

Do not implement bidirectional row synchronization between Konnaxion tables and Kristal/Runtime Pack storage.

### SemantiK Architect boundary

Use a generation request/response adapter; Architect must not mutate Konnaxion source state.

### kOA-Linux integration

Prefer deployment/component contracts at the platform boundary. Host privilege/resource/lifecycle concerns should not be implemented as Konnaxion business models.

## 13. Areas that are already architecturally strong

Preserve these patterns:

- `konnaxion.ekoh.services.contextual_analysis` is non-authoritative;
- `konnaxion.ekoh.services.rating_access` centralizes disclosure policy;
- `SourceConsultationBinding` is explicit;
- ethiKos stance/argument ownership is local;
- Smart Vote reading baseline and advisory result are separate;
- privacy filtering is performed server-side;
- frontend `decide.ts` does not copy the baseline into the reading when the endpoint returns no reading.

## 14. Qualification-tool alignment is tracked separately

The 2026-09-15 full qualification exposed several issues that are not architecture changes and therefore should not be mixed into sections 1–13:

- frontend ESLint is not currently green;
- the canonical full-scan still allows Jest to pass with no tests;
- the full-scan browser phase does not reproduce the same backend/seed orchestration that makes N05 pass;
- backend release qualification should use a clean test DB rather than inheriting `--reuse-db` state;
- older EkoH tests need the same `ekoh_smartvote` schema scope used by current services/tests;
- two Capsule Manager `secrets_not_default` security-gate tests are failing;
- LevelUpDiag N09 currently conflates HTTP reachability with endpoint validity.

These are qualification/tooling or test-fixture closure items. Their current evidence and closure rules are maintained in `QUALIFICATION_STATUS.md`.

## 15. Navigation shell alignment overlay

The accepted navigation contract is documented in `NAVIGATION_AND_SHELL_CONTRACT.md`. The prepared frontend alignment should be treated as a coordinated shell change rather than independent label edits.

Required alignment points:

- centralize suite keys, visible labels, landing routes and switcher grouping in one configuration (for example `frontend/routes/suites.ts`);
- canonical visible spelling is **ethiKos** while technical keys/routes remain `ethikos`;
- map `/konsensus/*` to the ethiKos sidebar by default and expose `Konsensus` under `ethiKos > Decide`;
- remove Konsensus and Reports links from EkoH navigation;
- expose `/reports/*` as standalone **Insights** rather than as a KonTrol sidebar group;
- keep KonTrol focused on operations/governance administration;
- align keenKonnect, KonnectED and Kreative route groups with accepted product ownership;
- rename the KonnectED `/teams-collaboration/team-builder` visible action to **Create team** without requiring a URL migration;
- use the Team Builder order `Sessions → Problems → People & Constraints`;
- remove the unused parallel `frontend/components/teambuilder/TeamBuilderSidebar.tsx` taxonomy;
- route obsolete Team Builder overview links to existing pages instead of non-existent `/humans/language`, `/humans/geo` or `/humans/schedules` paths;
- redirect `/konsensus/admin` to `/kontrol/konsensus` so there is one canonical administration surface;
- make grouped sidebar sections collapsible and select/breadcrumb by the most specific route match;
- add navigation-shell browser coverage for `/konsensus`, `/reports`, switcher landing routes and visible sidebar destinations.

This section is a code-alignment requirement, not proof that the overlay has been applied or qualified in a particular build.

