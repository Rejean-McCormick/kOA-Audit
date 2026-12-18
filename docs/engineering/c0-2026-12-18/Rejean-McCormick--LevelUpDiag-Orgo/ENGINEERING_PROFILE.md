# Rejean-McCormick/LevelUpDiag-Orgo

- Profil genere : 2026-12-18T02:11:25.906620+00:00
- SHA-256 du rapport original : `c012954bb2b47e4a743139edfd3a4bc63828c959b3847d201398ed0fefe95646`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **130** files in the active engineering surface
- **66** active source files
- **42** production source files
- **24** test source files
- **24** active documentation files
- **4,170** production nonblank physical source lines
- **2,059** test nonblank physical source lines
- **4** schema-related files
- **154** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,470 |
| TypeScript | 604 |
| JavaScript | 87 |
| HTML | 41 |
| PowerShell | 19 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 16 | 16 | 0 | 1,673 |
| `tools` | 22 | 10 | 6 | 1,653 |
| `levels` | 12 | 12 | 0 | 1,206 |
| `tests` | 14 | 14 | 0 | 928 |
| `browser` | 12 | 8 | 0 | 645 |
| `adapters` | 3 | 3 | 0 | 87 |
| `(root)` | 28 | 3 | 5 | 37 |
| `docs` | 12 | 0 | 12 | 0 |
| `verification` | 8 | 0 | 1 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **455**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **30**
- Maximum CCN: **282**
- Functions with CCN > 15: **56**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **154** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Browser/E2E testing** — configured/detected via `browser/playwright.config.ts`
- **CI configuration** — configured/detected via `.github/workflows/self-test.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`, `tools/tandem_tour7/payload/schemas/campaign-summary.schema.json` (+1 more)

## Analysis Scope

- Active surface: **130** files
- Excluded `dependency-lock`: **1** files
- Excluded `diagnostic-evidence`: **212** files
- Excluded `local-ignore`: **377** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T02:11:25.613897+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
