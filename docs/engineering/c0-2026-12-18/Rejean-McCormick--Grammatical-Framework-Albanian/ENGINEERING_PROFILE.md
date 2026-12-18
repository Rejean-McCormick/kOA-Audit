# Rejean-McCormick/Grammatical-Framework-Albanian

- Profil genere : 2026-12-18T02:07:07.905578+00:00
- SHA-256 du rapport original : `8714e45c78181af24eda05e6de80a8e6543775eaf8477c33701ddb3de1bfbaeb`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **1,138** files in the active engineering surface
- **33** active source files
- **32** production source files
- **1** test source files
- **600** active documentation files
- **5,950** production nonblank physical source lines
- **154** test nonblank physical source lines
- **3** schema-related files
- **14** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,731 |
| PowerShell | 365 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 22 | 20 | 2 | 4,342 |
| `validation` | 484 | 11 | 44 | 1,189 |
| `(root)` | 6 | 1 | 2 | 475 |
| `AlbanianSQI` | 62 | 1 | 0 | 98 |
| `docs` | 552 | 0 | 552 | 0 |
| `resources` | 10 | 0 | 0 | 0 |
| `.github` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **243**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **40.4**
- Maximum CCN: **516**
- Functions with CCN > 15: **39**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **14** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **1,138** files
- Excluded `local-ignore`: **142** files
- Excluded `snapshot-noise`: **346** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T02:07:07.656723+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
