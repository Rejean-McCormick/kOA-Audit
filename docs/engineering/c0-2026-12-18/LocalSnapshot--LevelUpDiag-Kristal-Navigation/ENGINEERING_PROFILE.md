# LocalSnapshot/LevelUpDiag-Kristal-Navigation

- Profil genere : 2026-12-18T02:11:23.168923+00:00
- SHA-256 du rapport original : `be02b466a4cb9a39761d29e5e4ca2f903d818b26976b0e2a9827dac17db6360f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **61** files in the active engineering surface
- **35** active source files
- **28** production source files
- **7** test source files
- **14** active documentation files
- **1,710** production nonblank physical source lines
- **338** test nonblank physical source lines
- **2** schema-related files
- **30** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,040 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 12 | 12 | 0 | 761 |
| `levels` | 12 | 12 | 0 | 633 |
| `maintenance` | 8 | 3 | 2 | 347 |
| `tests` | 5 | 5 | 0 | 251 |
| `scripts` | 1 | 1 | 0 | 38 |
| `(root)` | 11 | 2 | 2 | 18 |
| `docs` | 10 | 0 | 10 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **143**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **35.4**
- Maximum CCN: **97**
- Functions with CCN > 15: **28**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **30** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **61** files
- Excluded `diagnostic-evidence`: **78** files
- Excluded `local-ignore`: **3** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T02:11:23.082503+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
