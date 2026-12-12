<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/iconik/index.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: 079710028d32254f6cff16e40c950170e8adfbecd733c854953e13abc732b15d -->

# Iconik — visual asset integration

**Owner:** [Iconik](https://github.com/Rejean-McCormick/Iconik). **Evidence:** supplied v0.2 source snapshot, 1 December 2026. Local application; cross-repository acceptance, Git revision and public release are not verified.

## Ownership and boundaries

Iconik owns project-scoped concept catalogs, artistic direction, editable compositions, image imports, Replicate FLUX.2 generation, image versions, explicit approvals and approved asset exports. It is independent of any curriculum or semantic platform. It does not own canonical Kristal assertions, educational content adoption, publication authorization or remote deployment.

| Interface | Artifact or behavior | Evidence and limits |
|---|---|---|
| Generic export | `iconik.assets/1.0` ZIP manifest and WebP assets | Approved versions only; SHA-256, byte count and source references; derived non-authoritative assets. |
| Konstellation Light / Full | Shared approved symbol sidecar | Snapshot-specific local connector patches; consumers must verify source identity and surface digest. No graph mutation or automatic publication. |
| Ekole | Specialized Québec and Pastorale visual workflows | Bundled in the supplied source; receiving content owners decide adoption. |
| Encyk | Generic export adapter | No receiving contract or qualified integration supplied. |

## Local operation

- Python local server binds `127.0.0.1` on an OS-assigned port. No fixed service port, OIDC registration or runtime admission is implied.
- Project data lives in `workspace/projects/<id>/`; imported content may retain its source language.
- Generation requires an explicit selection and Replicate token; requests may incur charges. No automatic generation.
- Export contains only approved versions. Revoking approval excludes a version from subsequent exports; previously extracted exports must be replaced by their consumers.
- Raster assets are not included in the supplied snapshot. No production or owner-to-owner qualification follows from source inspection.
