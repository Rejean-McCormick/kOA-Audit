# Rejean-McCormick/LevelUpDiag_SemantiK-Architect

- Profil genere : 2026-12-18T14:46:29.471811+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `3048d50ae9ad93c9fd7a69ea5bd8267bf3763dd474409444f88c9372043148fc`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **86** files in the active engineering surface
- **49** active source files
- **37** production source files
- **12** test source files
- **21** active documentation files
- **2,656** production nonblank physical source lines
- **468** test nonblank physical source lines
- **2** schema-related files
- **30** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 41 | 41 | 3,182 | 0 |
| test | 12 | 12 | 468 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 86 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 19 | 19 | 552 | 0 |
| content | 4 | 4 | 722 | 0 |
| configuration | 8 | 5 | 133 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 4 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,650** nonblank text lines
- Unique application + test candidates (within this project): **3,650** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,597 | 3,597 |
| Batch | 37 | 37 |
| PowerShell | 10 | 10 |
| Shell | 6 | 6 |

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

- Generated: `2026-12-18T14:46:29.351334+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
