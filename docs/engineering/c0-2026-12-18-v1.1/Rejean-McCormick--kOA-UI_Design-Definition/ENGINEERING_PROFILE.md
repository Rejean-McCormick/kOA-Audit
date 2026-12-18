# Rejean-McCormick/kOA-UI_Design-Definition

- Profil genere : 2026-12-18T14:48:37.469348+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `fa0b3144fc8c6e82695f495196c5185371020de9ec6758a9cc845d687e581c02`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **214** files in the active engineering surface
- **114** active source files
- **102** production source files
- **12** test source files
- **105** active documentation files
- **4,609** production nonblank physical source lines
- **183** test nonblank physical source lines
- **12** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 60 | 60 | 1,860 | 0 |
| test | 10 | 10 | 127 | 0 |
| review | 17 | 17 | 471 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 8 | 8 | 804 | 0 |
| documentation | 86 | 86 | 3,432 | 0 |
| content | 15 | 15 | 2,784 | 0 |
| configuration | 6 | 5 | 165 | 0 |
| asset | 10 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 861 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **1,987** nonblank text lines
- Unique application + test candidates (within this project): **1,950** nonblank text lines
- Exact duplicate candidate lines removed: **37**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 674 | 674 |
| Python | 654 | 654 |
| CSS | 398 | 361 |
| TypeScript | 109 | 109 |
| Batch | 83 | 83 |
| HTML | 65 | 65 |
| Svelte | 4 | 4 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| HTML | 2,829 |
| JavaScript | 939 |
| CSS | 598 |
| Python | 313 |
| TypeScript | 109 |
| Svelte | 4 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `documentation` | 49 | 38 | 49 | 2,831 |
| `labs` | 77 | 37 | 28 | 1,100 |
| `scripts` | 9 | 9 | 0 | 281 |
| `adapters` | 10 | 8 | 0 | 215 |
| `tests` | 10 | 10 | 0 | 127 |
| `components` | 4 | 4 | 0 | 117 |
| `reference` | 10 | 2 | 2 | 66 |
| `examples` | 3 | 3 | 0 | 40 |
| `showcase` | 3 | 3 | 0 | 15 |
| `docs` | 22 | 0 | 22 | 0 |
| `(root)` | 8 | 0 | 3 | 0 |
| `registry` | 5 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `templates` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **327**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **16.7**
- Maximum CCN: **106**
- Functions with CCN > 15: **21**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **12** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/check.yml`, `.github/workflows/facet-docs-reusable.yml`, `.github/workflows/publish-documentation.yml`

## Analysis Scope

- Active surface: **214** files
- Excluded `local-ignore`: **860** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **101**

## Measurement Notes

- Generated: `2026-12-18T14:48:37.188337+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
