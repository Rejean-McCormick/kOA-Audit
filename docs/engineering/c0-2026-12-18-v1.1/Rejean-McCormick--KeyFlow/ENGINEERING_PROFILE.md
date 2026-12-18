# Rejean-McCormick/KeyFlow

- Profil genere : 2026-12-18T14:40:30.173468+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `6991cd5d54ddb1cd53f14571b2c81e34b4b99abca0e9870bf428cdae5fefbddb`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **32** files in the active engineering surface
- **7** active source files
- **5** production source files
- **2** test source files
- **20** active documentation files
- **242** production nonblank physical source lines
- **66** test nonblank physical source lines

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 6 | 6 | 252 | 0 |
| test | 2 | 2 | 66 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 22 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 19 | 18 | 6,068 | 1 |
| content | 2 | 2 | 261 | 0 |
| configuration | 2 | 1 | 13 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **318** nonblank text lines
- Unique application + test candidates (within this project): **318** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 226 | 226 |
| Python | 72 | 72 |
| Batch | 10 | 10 |
| HTML | 7 | 7 |
| CSS | 3 | 3 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 226 |
| Python | 72 |
| HTML | 7 |
| CSS | 3 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `web` | 6 | 4 | 0 | 211 |
| `tests` | 2 | 2 | 0 | 66 |
| `(root)` | 7 | 1 | 3 | 31 |
| `docs` | 17 | 0 | 17 | 0 |

## Complexity

- Functions analyzed by Lizard: **85**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **33.8**
- Maximum CCN: **187**
- Functions with CCN > 15: **6**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **32** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:40:30.092762+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
