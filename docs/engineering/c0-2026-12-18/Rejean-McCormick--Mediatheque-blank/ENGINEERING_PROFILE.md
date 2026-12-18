# Rejean-McCormick/Mediatheque-blank

- Profil genere : 2026-12-18T02:11:35.188816+00:00
- SHA-256 du rapport original : `b3c6229fcbc038aa479f77192adeb75c8d8feb1a42a0a2f6875d292827b3d72b`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **70** files in the active engineering surface
- **14** active source files
- **9** production source files
- **5** test source files
- **18** active documentation files
- **1,337** production nonblank physical source lines
- **622** test nonblank physical source lines
- **47** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,796 |
| PowerShell | 124 |
| SQL | 39 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 8 | 5 | 1 | 1,213 |
| `tests` | 5 | 5 | 0 | 622 |
| `(root)` | 25 | 4 | 11 | 124 |
| `02_STORAGE` | 12 | 0 | 0 | 0 |
| `docs` | 6 | 0 | 6 | 0 |
| `04_EXPORTS` | 5 | 0 | 0 | 0 |
| `03_IMPORTS` | 4 | 0 | 0 | 0 |
| `01_DB` | 1 | 0 | 0 | 0 |
| `07_BACKUPS` | 1 | 0 | 0 | 0 |
| `08_LOGS` | 1 | 0 | 0 | 0 |
| `documents` | 1 | 0 | 0 | 0 |
| `kristals` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **125**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **23.8**
- Maximum CCN: **205**
- Functions with CCN > 15: **14**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **47** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **70** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **3** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:11:35.121621+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
