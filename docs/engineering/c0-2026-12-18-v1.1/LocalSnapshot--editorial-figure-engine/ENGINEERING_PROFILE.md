# LocalSnapshot/editorial-figure-engine

- Profil genere : 2026-12-18T14:36:16.773960+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `1dda255b4afa262023574de5ff172230f0e1827f8f25986e0601847c76144ca6`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **106** files in the active engineering surface
- **22** active source files
- **20** production source files
- **2** test source files
- **13** active documentation files
- **2,247** production nonblank physical source lines
- **52** test nonblank physical source lines
- **1** schema-related files
- **6** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 25 | 25 | 2,475 | 0 |
| test | 2 | 2 | 52 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 12 | 12 | 430 | 0 |
| content | 23 | 23 | 1,123 | 0 |
| configuration | 4 | 3 | 229 | 0 |
| asset | 40 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,527** nonblank text lines
- Unique application + test candidates (within this project): **2,527** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,473 | 2,473 |
| Batch | 54 | 54 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,299 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `figure_engine` | 18 | 18 | 0 | 2,211 |
| `tests` | 2 | 2 | 0 | 52 |
| `(root)` | 22 | 2 | 9 | 36 |
| `gallery` | 40 | 0 | 0 | 0 |
| `examples` | 20 | 0 | 0 | 0 |
| `docs` | 4 | 0 | 4 | 0 |

## Complexity

- Functions analyzed by Lizard: **163**
- Median cyclomatic complexity (CCN): **6**
- 95th percentile CCN: **41.2**
- Maximum CCN: **378**
- Functions with CCN > 15: **28**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **6** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **106** files

## Measurement Notes

- Generated: `2026-12-18T14:36:16.742963+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
