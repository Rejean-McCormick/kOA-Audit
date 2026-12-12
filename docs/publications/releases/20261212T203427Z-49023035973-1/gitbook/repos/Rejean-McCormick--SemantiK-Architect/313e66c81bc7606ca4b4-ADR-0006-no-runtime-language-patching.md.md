<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK-Architect/blob/a90c3832f3afb269ad8829b597cb0b2913588d3c/docs/adr/ADR-0006-no-runtime-language-patching.md | commit: a90c3832f3afb269ad8829b597cb0b2913588d3c | SHA-256: dd85fa0cea47969418c40ccbc507bae7342ed9d839e86bd3f32f7177d52e2c49 -->

# ADR-0006 — No runtime language patching or hidden fallback

Status: **accepted**

## Context

Fallback renderers hide underdeveloped grammar and produce false success.

## Decision

Only released language/profile artifacts may serve production. Grammar gaps are fixed in the GF language repository and revalidated.

## Consequences

Failures are explicit; no family-engine/safe-mode duplicate grammar.
