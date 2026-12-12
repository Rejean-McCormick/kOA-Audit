<!-- Frozen source: https://github.com/Rejean-McCormick/kristal-public/blob/6d00d17639514f3755fa39ba9e026f981dc3ec09/docs/RELEASE_GATES.md | commit: 6d00d17639514f3755fa39ba9e026f981dc3ec09 | SHA-256: 38e17e6f45384bc910ac694aed5675ec981fe8024751fd094b358d96cf431b4e -->

# Release gates: C3 structural integrity is not publication approval

| Gate | Evidence | Current supplied snapshot |
| --- | --- | --- |
| G0: approved Framework revision | Full SHA and matching v10 contract set, independent of branch names | **NOT VERIFIED** |
| G1: real Kit read surface | Exact non-sensitive, ready files from Authoring Kit, with source state and provenance | **NOT VERIFIED for an authorized exact Zoology staging**; presence of repository files alone does not qualify the source |
| G2: Manager sync manifest and collection index | Checked file list/size/SHA, `surface_digest`, `index_digest`, exact state ref | **FILES PRESENT, GATE NOT PASSED**: `kristals/index.json` and the Zoology sync manifest are in the 2026-11-23 snapshot, but collection-wide C3 integrity is still blocked |
| G3: C3 structural audit | `validate-index` PASS on exact staged bytes | **BLOCKED** |
| G4: independent C1 qualification | Authenticated receipt bound to exact state/revision/scope | **NOT VERIFIED** |
| G5: C2 authorization before public upload | Real signer, revocation, scope, paths and visibility | **NOT VERIFIED** |
| G6: public synchronization | Protected, reviewed write by authorized operator with exact scope | **NOT AUTHORIZED by this repository** |
| G7: immutable publication | Separate verified release/tag/attestation after approval | **DISABLED in existing workflow** |
| G8: activation / consumer intake | Independently authorized channel and pinned reader release | **NOT VERIFIED** |

**Snapshot recheck (2026-11-23):** the supplied ZIP contains `kristals/index.json` and `kristals/zoology/.kristal/sync-manifest.json`. The Aerospace member still references `normalized-KA-KS-candidates.jsonl.gz`, which the supplied ZIP omits (though the file was observed on GitHub `main` during the audit). This is an **incomplete capture**, not evidence that an approved end-to-end staging set is valid. Exact source bytes, managed-file hashes, G1/G2 proof and a clean `validate-index` result remain required. G3 stays `BLOCKED`; C1/C2 remain `NOT VERIFIED` and publication is not authorized. Do not fabricate missing bytes or reconstruct evidence merely to force a passing gate.

The `kristal-qualify.yml` workflow is named historically: its checks are C3 structural checks **only**. It cannot replace C1 or C2. The `kristal-publish.yml` workflow is intentionally `contents: read`, always ends `BLOCKED`, and contains **no** GitHub Release operation.

The `c3-regression-tests.yml` workflow is only a unit-test job and may pass while the actual hosted collection is incomplete. A build, a successful test or a green badge does not authorize a public write. Publishing a pull request containing confidential bytes to a public repository already exposes them; permission must precede that step.

Do not release real Kristals until each gate is proved on the **same exact revision**, with operator and domain-owner approval.
