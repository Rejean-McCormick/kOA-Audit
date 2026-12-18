# Rejean-McCormick/UCKK-Ops-Console

- Profil genere : 2026-12-18T02:12:18.190861+00:00
- SHA-256 du rapport original : `c9fcd3bffceeea04be786c747523b3d2f4bca780f54caf5c402102a51d85f561`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **61** files in the active engineering surface
- **9** active source files
- **8** production source files
- **1** test source files
- **25** active documentation files
- **5,277** production nonblank physical source lines
- **53** test nonblank physical source lines
- **6** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| PowerShell | 5,173 |
| Python | 157 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `app` | 4 | 4 | 0 | 4,553 |
| `(root)` | 11 | 2 | 4 | 424 |
| `tools` | 2 | 2 | 0 | 300 |
| `tests` | 1 | 1 | 0 | 53 |
| `docs` | 19 | 0 | 19 | 0 |
| `lib` | 10 | 0 | 0 | 0 |
| `modules` | 10 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |
| `legacy` | 1 | 0 | 1 | 0 |
| `recovery` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **14**
- Median cyclomatic complexity (CCN): **1.5**
- 95th percentile CCN: **38.55**
- Maximum CCN: **47**
- Functions with CCN > 15: **2**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **6** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **61** files
- Excluded `diagnostic-evidence`: **84** files
- Excluded `local-ignore`: **102** files
- Excluded `snapshot-noise`: **2** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:12:18.060639+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
