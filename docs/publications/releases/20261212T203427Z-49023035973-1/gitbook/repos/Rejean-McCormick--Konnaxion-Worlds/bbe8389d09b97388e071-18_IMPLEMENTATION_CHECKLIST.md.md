<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion-Worlds/blob/116f46aab6101a47aa03fa40034ea0df36ec99b7/docs/Technical-Reference/Worlds/18_IMPLEMENTATION_CHECKLIST.md | commit: 116f46aab6101a47aa03fa40034ea0df36ec99b7 | SHA-256: 6789ce1a67fb869c5a27e3279b366cb17eca85220f6330e0aea2e2f207ce12bb -->

# Implementation Checklist

> **KX-UNIVERSES-1 extension:** Read `20_UNIVERSES.md` before applying this document.
> It supersedes older assumptions that World identity is globally keyed or that `/w/{world_key}` is the final canonical route.
> All WorldRelease isolation invariants in this document remain in force.


## Architecture

- [ ] `KX-WORLDS-1` v1.1 docs committed.
- [ ] Production target documented: one logical deployment supporting ~120 registered Worlds.
- [ ] Existing AI/domain ownership docs referenced.
- [ ] `konnaxion.worlds` canonical owner created.
- [ ] No alternate scenario-column multi-tenancy introduced.
- [ ] No destructive World toggle.

## Control plane

- [ ] World model.
- [ ] WorldRelease model.
- [ ] WorldMembership.
- [ ] WorldPersona.
- [ ] WorldAuditEvent.
- [ ] Seed provenance.
- [ ] Snapshot registry.

## Context

- [ ] `/w/{world_key}` UI route.
- [ ] `/api/w/{world_key}` runtime route.
- [ ] WorldResolver.
- [ ] request pinning.
- [ ] `WorldRuntime` ContextVar.
- [ ] missing context fails.
- [ ] response headers.

## PostgreSQL

- [ ] generated safe schema names.
- [ ] provisioner.
- [ ] domain scoped migration runner.
- [ ] EkoH/Smart Vote scoped migration runner.
- [ ] schema canaries.
- [ ] nested scope guard.
- [ ] no World-owned fallback tables in control/public after cutover.

## Seeds/import

- [ ] World Pack manifest.
- [ ] pack checksum.
- [ ] release-aware importer.
- [ ] namespaced persona usernames.
- [ ] no title/name natural key collisions.
- [ ] DemoScenarioImport linked to Release.
- [ ] ISCED fixture load per EkoH schema.
- [ ] source-vs-reading contract preserved.

## EkoH/Smart Vote

- [ ] EkoH profile changes with World.
- [ ] Smart Vote binding cannot cross World.
- [ ] reading has World/Release provenance.
- [ ] source rows never receive derived weight.
- [ ] no global person weight.

## Infrastructure

- [ ] cache namespace helper.
- [ ] WorldTask base / explicit task context.
- [ ] Beat enumeration policy.
- [ ] WebSocket namespace/pinning.
- [ ] search filter injection.
- [ ] embedding namespace.
- [ ] media namespace.
- [ ] analytics World fields.
- [ ] structured logs.

## Frontend

- [ ] World switcher.
- [ ] World switcher search/type-ahead usable with ~120 Worlds.
- [ ] recent/favorite or equivalent fast-access UX for large catalog.
- [ ] hard-navigation v1.
- [ ] query/cache reset.
- [ ] stale-response rejection.
- [ ] View As separate.
- [ ] current World always visible.

## Releases/ops

- [ ] build new Release.
- [ ] production build/provision/import runs outside user World-switch path.
- [ ] queued build concurrency/resource limit.
- [ ] lightweight liveness/readiness separated from deep all-World health.
- [ ] Release retention policy suitable for ~120 Worlds.
- [ ] validation report.
- [ ] promote pointer.
- [ ] dirty marker.
- [ ] snapshot.
- [ ] restore to new Release.
- [ ] archive.
- [ ] purge protections.
- [ ] incident runbook.

## Tests

- [ ] two Worlds with colliding display keys.
- [ ] ORM isolation.
- [ ] EkoH isolation.
- [ ] Smart Vote isolation.
- [ ] cache isolation.
- [ ] task isolation.
- [ ] search isolation.
- [ ] WebSocket isolation.
- [ ] media isolation.
- [ ] missing-context failure.
- [ ] public fallback guard.
- [ ] stale frontend response.
- [ ] snapshot/restore.
- [ ] 120 registered Worlds scale campaign.
- [ ] A -> B -> C -> A production switch acceptance.
- [ ] concurrent clients in different Worlds.
- [ ] switch proves no build/import/reset/restart/global cache flush.

## AI drift

- [ ] AI_LOCK.yaml read by agent workflow.
- [ ] invariant IDs referenced in PR/task.
- [ ] ADR required for architecture change.
- [ ] current vs target explicitly labeled.

## Ecosystem boundary / documentation alignment

- [x] Worlds control plane documented as Konnaxion-local, not ecosystem-global.
- [x] Seed Pack/WorldRelease/Snapshot distinguished from Kristal v6 `kristal_state` and Kristal artifact identities.
- [x] Promote Release distinguished from Kristal `actionability` and physical Runtime Pack activation.
- [x] Kristal `automatic` documented as automation eligibility, never execution authority.
- [x] World/Release runtime scope distinguished from Kristal v6 `applicability`.
- [x] Kristal projections required to preserve stable Universe/World/Release provenance.
- [ ] Any future IK adapter has dedicated profile-level integration tests before being called qualified.
