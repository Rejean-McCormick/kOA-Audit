# Rejean-McCormick/Kolor

- Profil genere : 2026-12-18T14:42:00.187790+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `600131786e585b4ef826d1a3c2efec7a5ea456de78f5578916574389cd1977fc`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **407** files in the active engineering surface
- **10** active source files
- **5** production source files
- **5** test source files
- **62** active documentation files
- **803** production nonblank physical source lines
- **385** test nonblank physical source lines
- **26** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 9 | 9 | 1,967 | 0 |
| test | 5 | 5 | 385 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 92 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 60 | 60 | 1,338 | 0 |
| content | 13 | 13 | 4,242 | 0 |
| configuration | 3 | 1 | 1 | 0 |
| asset | 315 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 1 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,352** nonblank text lines
- Unique application + test candidates (within this project): **2,352** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,318 | 2,318 |
| Batch | 34 | 34 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,188 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `(root)` | 27 | 5 | 9 | 803 |
| `tests` | 6 | 5 | 0 | 385 |
| `projet` | 352 | 0 | 38 | 0 |
| `wiki` | 11 | 0 | 11 | 0 |
| `plans` | 5 | 0 | 0 | 0 |
| `docs` | 4 | 0 | 4 | 0 |
| `data` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **76**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **23.5**
- Maximum CCN: **130**
- Functions with CCN > 15: **10**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **26** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **407** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:42:00.019846+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
