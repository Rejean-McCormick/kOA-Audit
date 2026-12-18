# MA-Gustave/Ars-Magna-Defluens

- Profil genere : 2026-12-18T14:36:03.347788+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `fe52f33f7904d36da82b8b6a7924e8c2be9e519a1a5f2c262d0c84eefdf5bf06`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,169** files in the active engineering surface
- **26** active source files
- **16** production source files
- **10** test source files
- **662** active documentation files
- **3,272** production nonblank physical source lines
- **759** test nonblank physical source lines
- **46** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 443 | 443 | 5,923 | 0 |
| test | 10 | 10 | 759 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 662 | 662 | 2,814 | 0 |
| content | 31 | 31 | 6,427 | 0 |
| configuration | 2 | 0 | 0 | 0 |
| asset | 3 | 0 | 0 | 0 |
| other | 18 | 0 | 0 | 0 |
| excluded | 422 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **6,682** nonblank text lines
- Unique application + test candidates (within this project): **5,512** nonblank text lines
- Exact duplicate candidate lines removed: **1,170**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Grammatical Framework | 2,497 | 1,327 |
| Python | 2,295 | 2,295 |
| JavaScript | 865 | 865 |
| HTML | 746 | 746 |
| Batch | 139 | 139 |
| CSS | 114 | 114 |
| PowerShell | 26 | 26 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,280 |
| JavaScript | 865 |
| HTML | 746 |
| CSS | 114 |
| PowerShell | 26 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `console` | 16 | 13 | 0 | 3,183 |
| `tests` | 10 | 10 | 0 | 759 |
| `tools` | 2 | 2 | 0 | 63 |
| `(root)` | 14 | 1 | 3 | 26 |
| `evidence` | 1,099 | 0 | 631 | 0 |
| `docs` | 28 | 0 | 28 | 0 |

## Complexity

- Functions analyzed by Lizard: **206**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **31.25**
- Maximum CCN: **144**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **46** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **1,169** files
- Excluded `local-ignore`: **421** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:36:03.125049+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
