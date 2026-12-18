# Rejean-McCormick/Iconik

- Profil genere : 2026-12-18T14:48:18.159331+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `5538ad6e83d1374a233def5e9b6b42da7a63b2a5213bdf47c826ca0e8f825647`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **10,670** files in the active engineering surface
- **81** active source files
- **64** production source files
- **17** test source files
- **693** active documentation files
- **8,595** production nonblank physical source lines
- **1,257** test nonblank physical source lines
- **66** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 66 | 66 | 9,022 | 0 |
| test | 17 | 17 | 1,257 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 10 | 10 | 233,561 | 0 |
| documentation | 692 | 692 | 2,812 | 0 |
| content | 1,086 | 1,086 | 80,475 | 0 |
| configuration | 3 | 1 | 1 | 0 |
| asset | 1,464 | 0 | 0 | 0 |
| other | 7,332 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **10,279** nonblank text lines
- Unique application + test candidates (within this project): **9,707** nonblank text lines
- Exact duplicate candidate lines removed: **572**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 6,647 | 6,087 |
| JavaScript | 2,483 | 2,483 |
| CSS | 540 | 540 |
| HTML | 435 | 423 |
| Batch | 174 | 174 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,694 |
| JavaScript | 3,006 |
| CSS | 593 |
| HTML | 559 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `compat` | 10,644 | 71 | 690 | 9,520 |
| `iconik` | 4 | 4 | 0 | 238 |
| `connecteurs` | 10 | 2 | 1 | 51 |
| `tests` | 1 | 1 | 0 | 22 |
| `web` | 3 | 3 | 0 | 21 |
| `(root)` | 6 | 0 | 2 | 0 |
| `catalogues` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **851**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **24.5**
- Maximum CCN: **825**
- Functions with CCN > 15: **75**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **66** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **10,670** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:48:15.707346+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
