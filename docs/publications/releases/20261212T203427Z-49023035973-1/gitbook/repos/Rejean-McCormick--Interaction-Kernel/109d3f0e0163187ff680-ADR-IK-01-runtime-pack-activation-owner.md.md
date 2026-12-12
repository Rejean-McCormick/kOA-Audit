<!-- Frozen source: https://github.com/Rejean-McCormick/Interaction-Kernel/blob/a9d19e24e09696182cc5fc029e62a94c46370a8f/docs/adrs/ADR-IK-01-runtime-pack-activation-owner.md | commit: a9d19e24e09696182cc5fc029e62a94c46370a8f | SHA-256: 4d9387d959df2bbb0df4873167ef04e988137e2e1c8043aeb49bad966ecd087f -->

# ADR-IK-01 — Runtime Pack activation owner

**Status:** Accepted

Konnaxion owns desired/application selection. When kOA-Linux is present, kOA-Linux owns physical verify/stage/activate/rollback state through `RuntimePackActivationPort`. Standalone Konnaxion may supply its own implementation. There must be exactly one authoritative activation state per deployment.
