# Rejean-McCormick/Mediatheque-blank

- Profil genere : 2026-12-18T14:46:31.636802+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `538b31161500397d2759b02d187df7853f6a31a45e9379e4afcbf633725271e0`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **70** files in the active engineering surface
- **14** active source files
- **9** production source files
- **5** test source files
- **18** active documentation files
- **1,337** production nonblank physical source lines
- **622** test nonblank physical source lines
- **47** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 8 | 8 | 314 | 0 |
| test | 5 | 5 | 622 | 0 |
| review | 5 | 5 | 1,220 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 98 | 0 |
| archive | 1 | 0 | 0 | 0 |
| documentation | 16 | 16 | 434 | 0 |
| content | 3 | 3 | 30 | 0 |
| configuration | 4 | 1 | 12 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 26 | 0 | 0 | 0 |
| excluded | 5 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **936** nonblank text lines
- Unique application + test candidates (within this project): **936** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 788 | 788 |
| PowerShell | 124 | 124 |
| Batch | 24 | 24 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,796 |
| PowerShell | 124 |
| SQL | 39 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 8 | 5 | 1 | 1,213 |
| `tests` | 5 | 5 | 0 | 622 |
| `(root)` | 25 | 4 | 11 | 124 |
| `02_STORAGE` | 12 | 0 | 0 | 0 |
| `docs` | 6 | 0 | 6 | 0 |
| `04_EXPORTS` | 5 | 0 | 0 | 0 |
| `03_IMPORTS` | 4 | 0 | 0 | 0 |
| `01_DB` | 1 | 0 | 0 | 0 |
| `07_BACKUPS` | 1 | 0 | 0 | 0 |
| `08_LOGS` | 1 | 0 | 0 | 0 |
| `documents` | 1 | 0 | 0 | 0 |
| `kristals` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **125**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **23.8**
- Maximum CCN: **205**
- Functions with CCN > 15: **14**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **47** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **70** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **3** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:46:31.514163+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
