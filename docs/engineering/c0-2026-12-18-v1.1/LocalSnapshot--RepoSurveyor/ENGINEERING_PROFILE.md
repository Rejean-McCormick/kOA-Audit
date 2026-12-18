# LocalSnapshot/RepoSurveyor

- Profil genere : 2026-12-18T14:46:56.549663+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `016156e86a00518f0800ad7efe97c9a23328474b4359445b8f00e93b7a354b5a`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **23** files in the active engineering surface
- **12** active source files
- **9** production source files
- **3** test source files
- **9** active documentation files
- **1,846** production nonblank physical source lines
- **258** test nonblank physical source lines
- **13** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 10 | 10 | 2,138 | 0 |
| test | 3 | 3 | 258 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 9 | 9 | 373 | 0 |
| content | 0 | 0 | 0 | 0 |
| configuration | 1 | 1 | 21 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,396** nonblank text lines
- Unique application + test candidates (within this project): **2,396** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,396 | 2,396 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,104 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `reposurveyor` | 9 | 9 | 0 | 1,846 |
| `tests` | 3 | 3 | 0 | 258 |
| `(root)` | 7 | 0 | 5 | 0 |
| `docs` | 4 | 0 | 4 | 0 |

## Complexity

- Functions analyzed by Lizard: **100**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **50.25**
- Maximum CCN: **250**
- Functions with CCN > 15: **24**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **13** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **23** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:46:56.513120+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
