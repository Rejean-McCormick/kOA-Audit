<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Snapshot-Contract-Reference | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: e61834061ecf5aa1c06ca3a367e49de9b8e421081a89d6946b1d565d3aa6ecd8 -->

# Contract shapes in the snapshot

**Snapshot / référence : 2026-12-07.** Local data descriptors; creative candidate review is not canonical acceptance.

Static extract of checked-in descriptors, not a validator. Nested constraints, references, composed schemas and native behavior must be checked in the original files.

[Related reference](Technical-Reference) · [Home](Home)

## `docs/schemas/character.schema.json`

SHA-256: `6dcd747bceeee87097639d6238e25e2467db71b12fdeef36bbb96288b37bcb30`

- `$id`: `"https://karacter.local/schemas/character.schema.json"`
- `title`: `"Karacter 6 character"`
- `$schema`: `"https://json-schema.org/draft/2020-12/schema"`
- `type`: `"object"`
- `additionalProperties`: `false`

| Field | Required at top level | Declared shape / constraints |
|---|---|---|
| `id` | yes | type="string"; minLength=1; maxLength=128 |
| `identity` | yes | $ref="identity.schema.json" |
| `polarities` | yes | type="array"; maxItems=40; items: $ref="polarity.schema.json" |
| `emotionalPalette` | yes | type="array"; maxItems=60; items: type="string" |
| `innerWorld` | yes | $ref="inner-world.schema.json" |
| `narrative` | yes | $ref="narrative.schema.json" |
| `visualSignature` | yes | $ref="visual-signature.schema.json" |
| `milestones` | yes | type="array"; maxItems=500; items: $ref="milestone.schema.json" |
| `createdAt` | yes | type="string"; format="date-time" |
| `updatedAt` | yes | type="string"; format="date-time" |
| `extensions` | no | type="object"; additionalProperties=true |

## `docs/schemas/image-asset.schema.json`

SHA-256: `b13d6b9aec2c0fdda60417836b82339a9a8fd3361454fefb490cc13df12320e6`

- `$id`: `"https://karacter.local/schemas/image-asset.schema.json"`
- `title`: `"Image asset metadata"`
- `$schema`: `"https://json-schema.org/draft/2020-12/schema"`
- `type`: `"object"`
- `additionalProperties`: `false`

| Field | Required at top level | Declared shape / constraints |
|---|---|---|
| `id` | yes | type="string"; minLength=1; maxLength=128 |
| `characterId` | yes | type="string"; minLength=1; maxLength=128 |
| `themeId` | yes | type="string"; minLength=1; maxLength=128 |
| `mode` | yes | type="string"; enum=["portrait","expressions","action"] |
| `mimeType` | yes | type="string"; enum=["image/png","image/jpeg","image/webp","image/avif"] |
| `width` | yes | type="integer"; minimum=1 |
| `height` | yes | type="integer"; minimum=1 |
| `byteLength` | yes | type="integer"; minimum=1 |
| `sha256` | yes | type="string"; pattern="^[a-f0-9]{64}$" |
| `createdAt` | yes | type="string"; format="date-time" |

## `docs/schemas/backup.schema.json`

SHA-256: `0c8c80b82a5a97defab8352c7573b63f62b327dea540fa186ffdc80d7fdf03fb`

- `$id`: `"https://karacter.local/schemas/backup.schema.json"`
- `title`: `"Portable Karacter 6 backup"`
- `$schema`: `"https://json-schema.org/draft/2020-12/schema"`
- `type`: `"object"`
- `additionalProperties`: `false`

| Field | Required at top level | Declared shape / constraints |
|---|---|---|
| `format` | yes | const="KaracterBackup" |
| `schemaVersion` | yes | const=6 |
| `exportedAt` | yes | type="string"; format="date-time" |
| `workspace` | yes | $ref="workspace.schema.json" |
| `assets` | yes | type="array"; items: type="object" |
| `manifest` | yes | type="object"; additionalProperties=false |
