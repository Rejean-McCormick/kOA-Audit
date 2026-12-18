# Rejean-McCormick/LevelUpDiag-Orgo

- Profil genere : 2026-12-18T14:46:24.690733+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `e41ee128c49c403c0e0e9dfb510a338e9b749f3d68e130e987c26475f245bc10`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **130** files in the active engineering surface
- **66** active source files
- **42** production source files
- **24** test source files
- **24** active documentation files
- **4,170** production nonblank physical source lines
- **2,059** test nonblank physical source lines
- **4** schema-related files
- **154** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 53 | 53 | 4,304 | 0 |
| test | 24 | 24 | 2,059 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 23 | 23 | 707 | 0 |
| content | 16 | 16 | 1,848 | 0 |
| configuration | 11 | 7 | 281 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 3 | 0 | 0 | 0 |
| excluded | 590 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **6,363** nonblank text lines
- Unique application + test candidates (within this project): **5,681** nonblank text lines
- Exact duplicate candidate lines removed: **682**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 5,474 | 4,792 |
| TypeScript | 604 | 604 |
| Batch | 130 | 130 |
| JavaScript | 87 | 87 |
| HTML | 41 | 41 |
| PowerShell | 19 | 19 |
| Shell | 8 | 8 |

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

- Generated: `2026-12-18T14:46:24.376766+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
