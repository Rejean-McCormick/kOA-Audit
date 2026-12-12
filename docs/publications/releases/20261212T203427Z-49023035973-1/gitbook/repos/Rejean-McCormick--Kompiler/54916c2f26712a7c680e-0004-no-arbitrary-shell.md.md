<!-- Frozen source: https://github.com/Rejean-McCormick/Kompiler/blob/d1c663d30d92970d9a6d3fa1740d732357fd1272/docs/ADR/0004-no-arbitrary-shell.md | commit: d1c663d30d92970d9a6d3fa1740d732357fd1272 | SHA-256: 5fcfeb66eada6c7264f0079c4a040493dea83aa3117552bcc7fed5b18e804d81 -->

# ADR 0004 — No Arbitrary Shell in Agent-facing Contracts

## Status

Accepted.

## Decision

No Kompiler v1 protocol message can carry an arbitrary shell command or executable path.

## Rationale

The LLM is an untrusted planner. Execution details belong to trusted local adapters. This is both safer and more portable.

## Consequences

Subprocess adapters use fixed executable/script mappings and argument vectors. New native commands require adapter changes, not arbitrary query-plan strings.
