<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK-Architect/blob/a90c3832f3afb269ad8829b597cb0b2913588d3c/docs/reference/DEFLUENS_CORE_ACCEPTANCE_v010.md | commit: a90c3832f3afb269ad8829b597cb0b2913588d3c | SHA-256: 31893f6a2803f4c16d4c2ee961ecb6fa870f29c8cc2815d63b9b69e5f34ea4be -->

# SemantiK Architect — Defluens core acceptance v0.10

The existing **`compose_core_request`** mapper and **`RequestValidator`** remain
sole authorities for the six-operation French/English development profile.

New public CLI:

```powershell
$env:PYTHONPATH = 'src'
python -m semantik_architect.adapters.inbound.cli.main defluens-core-batch C:\path\to\vectors.json
```

Input: `{"vectors":[{"case_id":"fr:attribute:positive","recipe":{"language":"fr","items":[...]}}]}`.
Up to 48 uniquely identified vectors, capped at 100 kB. Every vector is
validated through the existing canonical request mapper + validator. The
output supplies per-vector success/refusal and the canonical request on success.
A failure is reported explicitly; unknown concepts do not trigger fallbacks.

This command **does not** invoke a GF grammar, a runtime planner, or a
RuntimeSet publisher. It does not prove grammatical fidelity. Defluens checks
its own 36-vector matrix against this public response. Realization belongs to
the existing `preview-candidate` API and needs a locked candidate prepared by
WordBench. Both paths are development-only; no runtime activation is implied.
