# Rejean-McCormick/LevelUpDiag_SemantiK-Architect

- Profil genere : 2026-12-18T02:11:27.215154+00:00
- SHA-256 du rapport original : `596585c78c5b6107068d41dc029d5d93c1a81fec4194e4745402078e34b24e91`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **86** files in the active engineering surface
- **49** active source files
- **37** production source files
- **12** test source files
- **21** active documentation files
- **2,656** production nonblank physical source lines
- **468** test nonblank physical source lines
- **2** schema-related files
- **30** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,108 |
| PowerShell | 10 |
| Shell | 6 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 20 | 20 | 0 | 1,634 |
| `levelupdiag_core` | 13 | 13 | 0 | 953 |
| `tests` | 12 | 12 | 0 | 468 |
| `tools` | 1 | 1 | 0 | 43 |
| `(root)` | 18 | 3 | 3 | 26 |
| `docs` | 18 | 0 | 18 | 0 |
| `.github` | 2 | 0 | 0 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **171**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **31.5**
- Maximum CCN: **113**
- Functions with CCN > 15: **32**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **30** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **86** files
- Excluded `local-ignore`: **4** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T02:11:27.080769+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
