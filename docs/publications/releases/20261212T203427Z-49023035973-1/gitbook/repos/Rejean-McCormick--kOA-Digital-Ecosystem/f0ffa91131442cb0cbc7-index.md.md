<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/konstellation/index.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: 4a66cda2283dafa1d463ac0f4406f567bdb1c0538bb8fd1ad9c20cd85f10e9ad -->

# Konstellation — versioned integration

**Current offline observation (2026-11-27):** [Konstellation 1.0.0-rc.2 and Koreograph](koreograph-2026-11-27.md). The integration record below is retained as the historical 0.4 contract view; it is not the current application version.

Konstellation v0.4 is documented as a **reading and exploration application** in this contract view. Kristal retains authority over knowledge, provenance and epistemic metadata. SemantiK Architect (SA) fulfills an explicit communication request; the runtime orchestrator controls qualification and runtime activation. This page describes the recorded integration candidate, not a guarantee that every listed product is currently installed or integrated.

| Producer / owner | Contract or artifact | Responsibility |
|---|---|---|
| Kristal | Runtime Pack derived from Kristal v6 artifacts with `konstellation:reader-json-v1`, or Parquet with an explicit mapping | Identity, sources, policy and integrity; read projections remain derived |
| Konstellation | QuerySpec/ExplorationState 0.2, CommunicationRequest 1.0 | Selection, query and communication scope |
| SemantiK Architect | `konstellation-explorer-1`, bridge 1.0, CommunicationResult 1.0 | Faithful structured realization, French labels and coverage |
| Runtime Orchestrator | pipeline.lock 1.0, conformance CLI, activation 1.0 | Verification, qualification, promotion and activation |
| EncyKlopedia | Explicit handoff to the Kristal producer | Source preparation, **not** epistemic validation |

The realization feature remains disabled until SA publishes the requested runtime/profile/language combination. The supplied profile is a **candidate** pending GF compilation and conformance against the actual PGF. A candidate conformance command does not publish content; it is reserved for the offline pipeline.

Konstellation's tests cover criteria, pages, entities and negative filters. Metadata is not reduced to a yes/no validation flag. Incompatible capabilities must be rejected rather than silently converted to an empty result or fallback text.

Local reading does not require a new Interaction Kernel bus. HTTP connections are explicitly operator-configured; service URIs and credentials are not part of end-user queries.

## Publisher — local preparation only

[`Konstellation-Publisher`](publisher.md) is a separate tool from Konstellation Reader. Its public GitHub repository was confirmed as an identifier as of 2026-10-27, but the local checkout remote and publication of the reviewed code were not verified. The historical candidate `0.2.0-alpha.1` prepares and preflights packages **locally**; it blocks remote deployment pending independent permission, rollout and rollback qualification. This page grants no publication authority.

## Later C0 / v10 coordination

The v6 reader-profile mapping above is a preserved **versioned integration view**. The later [v10 harmonization](../kristal-v10-alignment/README.md) separately describes Konstellation as a navigator of Kristal fleets and concepts, while Manager owns the real instance registry and publication/read-surface synchronization. Neither this view nor the v10 proposal verifies a live fleet integration.
