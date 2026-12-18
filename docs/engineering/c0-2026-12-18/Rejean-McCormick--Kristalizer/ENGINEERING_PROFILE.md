# Rejean-McCormick/Kristalizer

- Profil genere : 2026-12-18T02:11:19.347421+00:00
- SHA-256 du rapport original : `69071cb48e95e7a966b1186fd3219b56b5b0547967f213f4c325aac906b3f21d`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **80** files in the active engineering surface
- **33** active source files
- **19** production source files
- **14** test source files
- **26** active documentation files
- **2,111** production nonblank physical source lines
- **715** test nonblank physical source lines
- **75** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,826 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristalizer` | 13 | 13 | 0 | 1,728 |
| `tests` | 14 | 14 | 0 | 715 |
| `tools` | 5 | 5 | 0 | 378 |
| `(root)` | 28 | 1 | 15 | 5 |
| `docs` | 9 | 0 | 9 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `LOT-K22-Kristalizer` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `examples` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **224**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **45**
- Maximum CCN: **321**
- Functions with CCN > 15: **44**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **75** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`

## Analysis Scope

- Active surface: **80** files
- Excluded `local-ignore`: **56,407** files
- Pruned dependency/cache/generated directories: **443**

## Measurement Notes

- Generated: `2026-12-18T02:11:15.420849+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
