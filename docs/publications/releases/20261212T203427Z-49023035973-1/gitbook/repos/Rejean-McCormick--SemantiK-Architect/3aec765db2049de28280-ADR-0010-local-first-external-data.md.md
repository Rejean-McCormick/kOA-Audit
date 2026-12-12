<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK-Architect/blob/a90c3832f3afb269ad8829b597cb0b2913588d3c/docs/adr/ADR-0010-local-first-external-data.md | commit: a90c3832f3afb269ad8829b597cb0b2913588d3c | SHA-256: 929ad1041fe5ce3309b5f1ce7a81b83b8ad692a7da53082dda152b93dfe08405 -->

# ADR-0010 — Local-first external data and Wikimedia interoperability

Status: **accepted**

## Context

The ecosystem uses Wikidata concepts but must not require live Wikimedia services.

## Decision

Support local mirrors and namespace-qualified references; Wikimedia-specific protocols remain adapters.

## Consequences

Offline operation and interoperability coexist without unnecessary rewriting.
