<!-- Frozen source: https://github.com/Rejean-McCormick/Kompiler/blob/d1c663d30d92970d9a6d3fa1740d732357fd1272/docs/05-security/permissions-actionability.md | commit: d1c663d30d92970d9a6d3fa1740d732357fd1272 | SHA-256: b3df07b6ee4eefc70fe5ea72083cfe5ef20d935f042154f4dff1cc332692c38d -->

# Permissions, Actionability, and Human Boundaries

## Fundamental rule

Kristal v6 may represent actionability modes such as `automatic`, `human_review`, `human_decision`, `manual`, `prohibited`, `insufficient_information`, and `not_applicable`.

Kompiler preserves these values as knowledge. It does not treat them as runtime permissions.

```text
actionability = automatic
≠ authorization to modify a system
```

## Kompiler v1 is read-oriented

`kompiler.query/1.1` can invoke only capabilities with `read_only=true`.

A future action system would require a separate protocol with:

- explicit target-system ownership contract;
- authentication;
- admission/authorization check;
- human approval modes where required;
- idempotency;
- receipts;
- rollback/compensation semantics.

None of those are implied by Context Pack data.

## Human review

The desktop UI MAY require explicit user approval before running a large read query, especially when it accesses sensitive local Kristals or adapters that declare network use. This is a Kompiler safety/control policy and is separate from Kristal actionability metadata.
