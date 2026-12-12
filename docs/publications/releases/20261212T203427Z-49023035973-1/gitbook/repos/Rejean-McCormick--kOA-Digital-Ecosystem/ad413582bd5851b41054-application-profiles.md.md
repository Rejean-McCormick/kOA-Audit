<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/identity-oidc/application-profiles.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: beefdeaa6da8a5fb42e3c2d0569596979d14135228b04c1bb9057a709adcb30b -->

# Application Identity Profiles

**Status:** Normative boundary profile; implementation maturity differs by application.

## 1) Orgo

Orgo uses a local account and local authorization model. When OIDC is enabled, the target resolution is:

```text
issuer + subject
-> Orgo local user
-> organization memberships
-> Orgo roles/permissions
```

The current Orgo implementation already contains local auth, SSO/OIDC, and identity services; implementations SHOULD extend those primitives rather than create a parallel identity subsystem.

## 2) Konnaxion

Konnaxion MUST keep a local account and local authorization model. OIDC support and account-linking details are implementation-specific and MUST be verified in the active runtime before conformance is claimed.

The Orgo<->Konnaxion business bridge is not an identity provider and MUST remain separate from human authentication.

## 3) UCKK-Moodle

UCKK-Moodle MUST retain local users, enrolments, roles/capabilities, academic authority, and administrative recovery.

```text
issuer + subject
-> Moodle local user
-> enrolments / contexts
-> Moodle roles/capabilities
```

Identity federation does not transfer UCKK-local academic/publication permissions to Orgo or Konnaxion. Konnaxion/eThikos decision authority is a separate business-domain concern and is not derived from OIDC roles.

## 4) Service integrations

Konnaxion/eThikos→Orgo decision handoff, Orgo→Konnaxion impact/publication, workers, and callbacks use dedicated machine credentials/scopes rather than human SSO sessions. Optional UCKK publication/distribution integrations use their own service identity when needed.


## Katalyse — 2026-11-30 coordination supplement

Katalyse candidate identity boundary: locally mapped user, current owner-resolved project context, explicit per-destination permission. Demo credentials are not production authority. [C0 return loop](../katalyse/README.md).
