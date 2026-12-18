# Rejean-McCormick/KorDiag

- Profil genere : 2026-12-18T02:09:38.623226+00:00
- SHA-256 du rapport original : `dc140b1ebfc78a8173bc899cb5a7c52238d25b5114763d0f46214fde1b9a12a8`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **151** files in the active engineering surface
- **38** active source files
- **34** production source files
- **4** test source files
- **16** active documentation files
- **3,013** production nonblank physical source lines
- **318** test nonblank physical source lines
- **3** schema-related files
- **33** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,327 |
| Shell | 4 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kordiag_core` | 15 | 15 | 0 | 1,665 |
| `tools` | 8 | 5 | 2 | 899 |
| `levels` | 13 | 13 | 0 | 553 |
| `tests` | 3 | 3 | 0 | 207 |
| `(root)` | 21 | 2 | 5 | 7 |
| `.kordiag` | 81 | 0 | 2 | 0 |
| `docs` | 7 | 0 | 7 | 0 |
| `schemas` | 3 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **174**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **31.95**
- Maximum CCN: **81**
- Functions with CCN > 15: **28**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **33** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/qualification.schema.json`, `schemas/report.schema.json`, `schemas/summary.schema.json`

## Analysis Scope

- Active surface: **151** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T02:09:38.499426+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
