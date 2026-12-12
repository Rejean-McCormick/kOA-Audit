<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Authoring-Kit/blob/6f51f9a8dece9874e0a6b40ace18020c9a606e49/docs/19_TOOLCHAIN_ROLES.md | commit: 6f51f9a8dece9874e0a6b40ace18020c9a606e49 | SHA-256: 4c9086b856b7aa8adad465740a4e207fafb6226a07d211b1be8c8b2f22dc26ee -->

# 19 — Toolchain responsibility boundaries

| Component | Role and authority |
| --- | --- |
| Framework v10 | Normative candidate schema, semantic commitments, host-profile contracts and TCK |
| Local Authoring Kit | Initialize, check and build local v9 state, optional portable AI read surface |
| KristalDiag / C1 | Independent qualification of the exact scoped state/revision |
| GitHub Bootstrap / C2 | Network configuration, owner authorization and trust gates |
| Kristal Manager | Operator inventory, exact read-surface verification and authorized GitHub synchronization |
| C3 collection controller | Integrity of collection entries, sync manifests and publication candidate |
| Arketype | Non-normative archetype templates and design guidance |
| Konstellation | Read-only navigation across accessible Kristals and within a selected state |
| Kompiler | Read-only retrieval and provenance-preserving context packs |

The authoritative file source is never moved to a convenient reader or controller merely because the reader can parse it. An index is not a canon; a GitHub URL is not a State Commitment; a passing test is not permission to publish.
