<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion-Worlds/blob/116f46aab6101a47aa03fa40034ea0df36ec99b7/docs/Technical-Reference/Worlds/02_GLOSSARY.md | commit: 116f46aab6101a47aa03fa40034ea0df36ec99b7 | SHA-256: 29e5b9325ac53a38e947ecadf443d719609fc261435d1ed7993d51d4ba435fcc -->

# Glossary — Konnaxion Worlds

> **KX-UNIVERSES-1 extension:** Read `20_UNIVERSES.md` before applying this document.
> It supersedes older assumptions that World identity is globally keyed or that `/w/{world_key}` is the final canonical route.
> All WorldRelease isolation invariants in this document remain in force.


Precise terminology is part of the architecture lock.

## World

A stable logical civic environment.

Examples:
- `cuny-political-philosophy`;
- `hydro-ai-governance`;
- `quebec-democracy`.

A user selects a World. The World points to one current `WorldRelease`.

A World is **not**:
- a seed file;
- a scenario;
- a Docker stack;
- a database copy of the code;
- a user session.

## World Key

Stable URL-safe identifier for a World.

Example:

```text
cuny-political-philosophy
```

The World key is used for resolution, not directly as an SQL identifier.

## WorldRelease

A physical runtime generation of a World.

It owns:
- `domain_schema`;
- `ekoh_schema`;
- seed/build provenance;
- status;
- validation state.

A World can have multiple Releases, but only one is current.

## Current Release

The `WorldRelease` currently served for a logical World.

This is a server/control-plane pointer.

It is not the same as the World selected by one browser user.

## Seed Pack

Versioned source material capable of building a World Release.

It may contain:
- one or more ethiKos scenario JSON files;
- EkoH contextual data;
- source documents;
- media;
- World manifest;
- fixture requirements.

Seed Pack content is reproducible input, not live runtime state.

## Scenario

A logical import/provenance unit inside a World Release.

The existing `scenario_key` remains useful for tracing and replacing one scenario within a Release.

A Scenario is not the World isolation boundary.

## Snapshot

Point-in-time capture of mutable runtime state.

Use cases:
- before a live presentation;
- before a large import;
- before risky demo interactions;
- reproducible restore.

Snapshot differs from Seed Pack:
- Seed Pack = authored input;
- Snapshot = captured runtime state.

## Platform Principal

The real authenticated Konnaxion user represented by `request.user`.

Examples:
- administrator;
- developer;
- presenter;
- normal authenticated participant.

Platform Principals are global.

## World Persona

World-specific identity presented as a participant/actor.

Examples:
- Carol Gould in the CUNY demonstration;
- an AI energy expert in Hydro/AI;
- a simulated citizen.

A World Persona is not automatically a real authenticated account.

## Persona Bridge User

v1 compatibility technique: a globally stored Django `User` row used because existing Konnaxion models have foreign keys to `AUTH_USER_MODEL`.

Persona Bridge Users must use namespaced usernames and World membership.

## World Membership

Permission or participation relationship between a global principal/persona and a World.

Do not confuse:
- authorization membership;
- civic participation role;
- ethiKos discussion role;
- View As selection.

## Selected World

The World currently represented in a browser route/request.

Canonical source: URL path.

Example:

```text
/w/cuny-political-philosophy/ethikos/...
```

## Promote Release

Admin operation changing `World.current_release`.

This is not what the user-facing World toggle does.

## Open / Select World

Per-user navigation operation.

No database mutation.

## Dirty Release

A current release whose live runtime state differs from its Seed Pack baseline because legitimate interactions occurred.

Dirty does not mean corrupted.

## Control Plane

Global shared infrastructure that manages Worlds but does not own their civic content.

## World Domain Schema

PostgreSQL schema containing World-owned Konnaxion domain tables other than the EkoH/Smart Vote legacy group.

Example:

```text
kx_w_cuny_r12
```

## EkoH Schema

PostgreSQL schema containing World-local EkoH and Smart Vote tables.

Example:

```text
kx_e_cuny_r12
```

## WorldRuntime

Immutable request/task-local resolved context:

```text
world_id
world_key
release_id
domain_schema
ekoh_schema
```

## View As

Presentation feature that changes the displayed/acting World Persona without changing `request.user`.

## Ecosystem artifact distinctions

These names are not aliases across systems:

```text
Konnaxion Worlds Seed Pack    != Kristal v6 kristal_state/build artifact
Konnaxion Worlds WorldRelease  != Kristal v6 state revision/exchange artifact
Konnaxion Worlds Snapshot      != Kristal v6 kristal_state
Promote WorldRelease           != Kristal actionability or host Runtime Pack activation
Worlds Control Plane           != kOA ecosystem control plane
```

Mappings require an explicit Interaction Kernel/Profile contract, may not erase source artifact identity, and may not treat Kristal `actionability` as execution authority.

## Kristal v7 / Kristall boundary terms

**Kristall** — Kristal v7 encyclopedic/meta-orchestration space over portable Kristals. It does not own Konnaxion Universe/World/WorldRelease lifecycle.

**KQ / KP / KA / KS** — namespace-scoped Kristall semantic identifiers. They remain external semantic identities from the Worlds engine perspective and are not World/Release routing or database-isolation keys.

**Semantic resonance** — candidate/vector similarity signal. It is not identity, equivalence, truth, causality, an assertion, or execution authority.

**Surface** — Kristall query-time oriented view. It is not a Konnaxion runtime World or database scope.
