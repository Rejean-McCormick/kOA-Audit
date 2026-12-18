# Rejean-McCormick/LevelUpDiag

- Profil genere : 2026-12-18T02:11:21.030821+00:00
- SHA-256 du rapport original : `c3a0d4dea3cb2e6deb119c33cd5a6498c54b3cf9c391fa0ff05141558cf6a820`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **114** files in the active engineering surface
- **54** active source files
- **33** production source files
- **21** test source files
- **32** active documentation files
- **2,685** production nonblank physical source lines
- **1,568** test nonblank physical source lines
- **2** schema-related files
- **99** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,494 |
| TypeScript | 604 |
| JavaScript | 87 |
| HTML | 41 |
| PowerShell | 19 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 15 | 15 | 0 | 1,518 |
| `levels` | 12 | 12 | 0 | 1,206 |
| `tests` | 13 | 13 | 0 | 760 |
| `browser` | 10 | 8 | 0 | 645 |
| `adapters` | 3 | 3 | 0 | 87 |
| `(root)` | 39 | 3 | 20 | 37 |
| `docs` | 11 | 0 | 11 | 0 |
| `verification` | 8 | 0 | 1 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **369**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **23.6**
- Maximum CCN: **282**
- Functions with CCN > 15: **40**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **99** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Browser/E2E testing** — configured/detected via `PLAYWRIGHT_ORGO.md`, `browser/playwright.config.ts`
- **CI configuration** — configured/detected via `.github/workflows/self-test.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **114** files
- Excluded `dependency-lock`: **1** files
- Excluded `diagnostic-evidence`: **70** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:11:20.905529+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
