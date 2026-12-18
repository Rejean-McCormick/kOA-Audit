# Rejean-McCormick/LevelUpDiag-kOA-Linux

- Profil genere : 2026-12-18T02:11:22.116725+00:00
- SHA-256 du rapport original : `0844855101c3d158e67b28ce3ae99bc07e5563819458688e19e92384ad35f347`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **84** files in the active engineering surface
- **50** active source files
- **36** production source files
- **14** test source files
- **19** active documentation files
- **2,824** production nonblank physical source lines
- **843** test nonblank physical source lines
- **2** schema-related files
- **66** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,661 |
| Shell | 6 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 20 | 20 | 0 | 1,809 |
| `levelupdiag_core` | 13 | 13 | 0 | 967 |
| `tests` | 14 | 14 | 0 | 843 |
| `scripts` | 1 | 1 | 0 | 32 |
| `(root)` | 18 | 2 | 4 | 16 |
| `docs` | 15 | 0 | 15 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **248**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **44**
- Maximum CCN: **229**
- Functions with CCN > 15: **35**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **66** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **84** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T02:11:22.016055+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
