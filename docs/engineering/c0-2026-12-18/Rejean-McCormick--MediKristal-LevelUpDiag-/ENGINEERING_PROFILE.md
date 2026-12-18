# Rejean-McCormick/MediKristal-LevelUpDiag-

- Profil genere : 2026-12-18T13:09:37.981402+00:00
- SHA-256 du rapport original : `be68c7d328c4c50584ade91e177bfd5af909800a5531cd43d160c6537bac45a0`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **98** files in the active engineering surface
- **52** active source files
- **40** production source files
- **12** test source files
- **21** active documentation files
- **2,640** production nonblank physical source lines
- **335** test nonblank physical source lines
- **2** schema-related files
- **29** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,963 |
| Shell | 12 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 19 | 19 | 0 | 1,138 |
| `levelupdiag_core` | 12 | 12 | 0 | 669 |
| `(root)` | 22 | 5 | 5 | 533 |
| `tests` | 12 | 12 | 0 | 335 |
| `probes` | 2 | 2 | 0 | 159 |
| `tools` | 2 | 2 | 0 | 141 |
| `docs` | 14 | 0 | 14 | 0 |
| `sample-results` | 12 | 0 | 2 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **204**
- Median cyclomatic complexity (CCN): **3.5**
- 95th percentile CCN: **46.95**
- Maximum CCN: **105**
- Functions with CCN > 15: **41**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **29** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **98** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T13:09:37.901673+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
