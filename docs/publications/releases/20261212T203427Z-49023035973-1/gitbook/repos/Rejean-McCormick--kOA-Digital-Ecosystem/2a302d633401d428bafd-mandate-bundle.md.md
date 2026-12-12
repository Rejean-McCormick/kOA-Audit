<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/30-artifacts/mandate-bundle.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: fb8dd6061fd39ba86ce45da51a420a9b56341806e7b21f67d633c6518874ae5f -->

# Mandate Bundle

Mandate Bundle is a kOA-owned governance/policy-context artifact where applicable. It does not replace owner-system authorization, Kristal validation/recognition, kOA-Linux Release Set compatibility or Runtime Pack active state.

## Consumption

- Orgo may reference mandate/policy context while authorizing governed work.
- Konnaxion may reference it for civic/application policy where applicable.
- `kristal_runtime` consumes only the authorization/policy references required by its activation contract and does not become governance-policy owner.
- kOA Node Agent executes privileged node operations only with the required authorization references.

For Runtime Pack activation on kOA-Linux, authoritative verification/active-state records remain with `kristal_runtime`; the mandate does not create a separate activation state.
