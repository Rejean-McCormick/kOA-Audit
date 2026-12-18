# Rejean-McCormick/Ekole-Kalendar

- Profil genere : 2026-12-18T14:36:17.706652+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `df9e91fbad00b1548f8758c8f2465920da2437b5b8572ee2e54d80ae53e6aef3`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **26** files in the active engineering surface
- **16** active source files
- **8** production source files
- **8** test source files
- **5** active documentation files
- **1,704** production nonblank physical source lines
- **569** test nonblank physical source lines
- **50** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 6 | 6 | 1,638 | 0 |
| test | 8 | 8 | 569 | 0 |
| review | 2 | 2 | 66 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 5 | 5 | 195 | 0 |
| content | 2 | 2 | 21,275 | 0 |
| configuration | 2 | 1 | 8 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,207** nonblank text lines
- Unique application + test candidates (within this project): **2,207** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 1,698 | 1,698 |
| CSS | 286 | 286 |
| HTML | 192 | 192 |
| Python | 31 | 31 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 1,764 |
| CSS | 286 |
| HTML | 192 |
| Python | 31 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 3 | 3 | 0 | 1,129 |
| `tests` | 8 | 8 | 0 | 569 |
| `(root)` | 6 | 2 | 2 | 478 |
| `data` | 4 | 2 | 0 | 66 |
| `scripts` | 1 | 1 | 0 | 31 |
| `docs` | 3 | 0 | 3 | 0 |
| `assets` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **157**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **12**
- Maximum CCN: **246**
- Functions with CCN > 15: **7**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **50** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **26** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:36:17.647109+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
