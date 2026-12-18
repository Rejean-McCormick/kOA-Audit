# Rejean-McCormick/Ekole-Pastorale

- Profil genere : 2026-12-18T14:36:15.747110+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4158f908a5ea0e339ed0f63d28d3c7386570b016ee538af566da3b50468a6d50`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,639** files in the active engineering surface
- **82** active source files
- **79** production source files
- **3** test source files
- **618** active documentation files
- **113,949** production nonblank physical source lines
- **159** test nonblank physical source lines
- **2** schema-related files
- **14** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 80 | 80 | 113,971 | 0 |
| test | 3 | 3 | 159 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 1,638 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 614 | 614 | 6,741 | 0 |
| content | 727 | 727 | 47,297 | 0 |
| configuration | 39 | 2 | 449 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 175 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **114,130** nonblank text lines
- Unique application + test candidates (within this project): **3,902** nonblank text lines
- Exact duplicate candidate lines removed: **110,228**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 114,100 | 3,872 |
| Batch | 22 | 22 |
| Shell | 8 | 8 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 114,100 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristals` | 1,408 | 64 | 544 | 103,744 |
| `extension-arketype` | 81 | 6 | 35 | 6,578 |
| `kristals-temoins` | 42 | 2 | 16 | 3,242 |
| `outils` | 4 | 4 | 0 | 296 |
| `tests` | 3 | 3 | 0 | 159 |
| `(root)` | 13 | 3 | 5 | 89 |
| `cours` | 32 | 0 | 0 | 0 |
| `publications` | 32 | 0 | 0 | 0 |
| `docs` | 18 | 0 | 18 | 0 |
| `contracts` | 2 | 0 | 0 | 0 |
| `curriculum` | 2 | 0 | 0 | 0 |
| `federation` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **180**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **36.1**
- Maximum CCN: **995**
- Functions with CCN > 15: **32**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **14** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **1,639** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **71**

## Measurement Notes

- Generated: `2026-12-18T14:36:15.333432+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
