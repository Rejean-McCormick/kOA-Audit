<!-- Frozen source: https://github.com/Rejean-McCormick/LevelUpDiag-kOA-Linux/blob/73740e7e4ba536852472985a44f76612e4998364/docs/RESULT_MODEL.md | commit: 73740e7e4ba536852472985a44f76612e4998364 | SHA-256: 9b4497138697abd4c398361e4f7a6f9f94bc975f585f5b465c58981c2d813de7 -->

# Result model

Level verdicts remain:

`PASS`, `WARN`, `FAIL`, `SKIP`, `BLOCKED`, `PARTIAL`, `ERROR`, `INFRA_ERROR`, `CONFIG_ERROR`.

Their meaning is local to a level. `BLOCKED` means that level could not establish its intended evidence because a prerequisite was unavailable. It does not mean every independent diagnostic must stop.

Campaign summaries add:

- `diagnostic_mode`: `debug`, `validation`, or `release`;
- `execution_verdict`: whether the diagnostic machinery completed without `ERROR`/`INFRA_ERROR`;
- `testability`: `COMPLETE` or `PARTIAL`;
- `conformance_verdict`: `NOT_EVALUATED` in DEBUG, otherwise the strict campaign verdict.

## DEBUG aggregation

- any `ERROR`/`INFRA_ERROR` -> campaign `ERROR`;
- any other non-PASS local verdict -> campaign `WARN`;
- otherwise -> `PASS`.

Thus target failures and missing prerequisites remain visible without turning routine development diagnosis into a global `BLOCKED` state.

## VALIDATION / RELEASE aggregation

Strict evidence semantics are preserved. `FAIL` remains failure, required unavailable evidence can block completion, and configuration/diagnostic errors are not accepted as success.


## Optional product removal evidence

An explicitly configured UI product with `required: false` can be absent and still produce a local `PASS` observation in the N06 UI-modularity diagnostic. This represents the intended independent-removal property, not a claim that the product was tested. A configured required product that is absent reports `BLOCKED`; missing configured markers on an available product report `FAIL`; invalid diagnostic configuration reports `CONFIG_ERROR`.
