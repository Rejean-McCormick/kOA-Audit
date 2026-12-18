# Rejean-McCormick/Mediatheque-Catho

- Profil genere : 2026-12-18T14:49:50.912642+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `c93f6ede7caf2d40c1f87dcc9674c01d52bae70dfd4d6a18c52e5f9441cb2eb2`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **36** files in the active engineering surface
- **19** active source files
- **13** production source files
- **6** test source files
- **8** active documentation files
- **1,434** production nonblank physical source lines
- **340** test nonblank physical source lines
- **45** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 15 | 15 | 2,077 | 0 |
| test | 6 | 6 | 340 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 7 | 7 | 167 | 0 |
| content | 6 | 6 | 2,401 | 0 |
| configuration | 2 | 1 | 1 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 47,279 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,417** nonblank text lines
- Unique application + test candidates (within this project): **2,417** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,144 | 2,144 |
| PowerShell | 190 | 190 |
| Batch | 83 | 83 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,584 |
| PowerShell | 190 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 20 | 13 | 1 | 1,584 |
| `(root)` | 15 | 6 | 6 | 190 |
| `docs` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **158**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **51.45**
- Maximum CCN: **197**
- Functions with CCN > 15: **26**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **45** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **36** files
- Excluded `local-ignore`: **47,279** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T14:49:49.231068+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
