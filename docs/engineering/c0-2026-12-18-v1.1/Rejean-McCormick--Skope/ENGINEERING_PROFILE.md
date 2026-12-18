# Rejean-McCormick/Skope

- Profil genere : 2026-12-18T14:47:15.272154+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `351dfc39da2538705c52782631237600b42de02817660f98a6b6e1b067d59ea7`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **515** files in the active engineering surface
- **133** active source files
- **96** production source files
- **37** test source files
- **218** active documentation files
- **10,180** production nonblank physical source lines
- **2,881** test nonblank physical source lines
- **3** migration-related files
- **3** schema-related files
- **177** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 107 | 107 | 10,939 | 0 |
| test | 37 | 37 | 2,881 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 510 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 211 | 211 | 5,364 | 0 |
| content | 133 | 133 | 49,390 | 0 |
| configuration | 20 | 16 | 1,001 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 6 | 0 | 0 | 0 |
| excluded | 3 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **13,820** nonblank text lines
- Unique application + test candidates (within this project): **13,583** nonblank text lines
- Exact duplicate candidate lines removed: **237**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 11,465 | 11,228 |
| JavaScript | 1,451 | 1,451 |
| CSS | 275 | 275 |
| HTML | 259 | 259 |
| PowerShell | 259 | 259 |
| Batch | 111 | 111 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 10,817 |
| JavaScript | 1,451 |
| CSS | 275 |
| PowerShell | 259 |
| HTML | 259 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `skope` | 44 | 44 | 0 | 6,258 |
| `encyk` | 375 | 56 | 183 | 4,216 |
| `tests` | 32 | 32 | 0 | 2,475 |
| `tools` | 1 | 1 | 0 | 112 |
| `(root)` | 29 | 0 | 19 | 0 |
| `docs` | 12 | 0 | 12 | 0 |
| `scopes` | 8 | 0 | 2 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `config` | 3 | 0 | 0 | 0 |
| `fixtures` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `contracts` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,103**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **33**
- Maximum CCN: **319**
- Functions with CCN > 15: **133**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **177** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **515** files
- Excluded `local-ignore`: **3** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T14:47:15.018078+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
