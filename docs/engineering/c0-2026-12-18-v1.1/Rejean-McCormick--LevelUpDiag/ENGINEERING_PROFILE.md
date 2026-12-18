# Rejean-McCormick/LevelUpDiag

- Profil genere : 2026-12-18T14:46:27.980114+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4b5187ccebca0e66e5e7c4dea53a19ef5de0928dac30a196f89ff7274be3430f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **114** files in the active engineering surface
- **54** active source files
- **33** production source files
- **21** test source files
- **32** active documentation files
- **2,685** production nonblank physical source lines
- **1,568** test nonblank physical source lines
- **2** schema-related files
- **99** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 36 | 36 | 2,707 | 0 |
| test | 21 | 21 | 1,568 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 104 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 30 | 29 | 783 | 1 |
| content | 17 | 17 | 1,266 | 0 |
| configuration | 8 | 5 | 126 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 74 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **4,275** nonblank text lines
- Unique application + test candidates (within this project): **4,275** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,498 | 3,498 |
| TypeScript | 604 | 604 |
| JavaScript | 87 | 87 |
| HTML | 41 | 41 |
| PowerShell | 19 | 19 |
| Batch | 18 | 18 |
| Shell | 8 | 8 |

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

- Generated: `2026-12-18T14:46:27.823733+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
