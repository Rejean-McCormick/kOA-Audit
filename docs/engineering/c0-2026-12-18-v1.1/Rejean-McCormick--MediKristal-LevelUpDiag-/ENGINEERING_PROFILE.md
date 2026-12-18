# Rejean-McCormick/MediKristal-LevelUpDiag-

- Profil genere : 2026-12-18T14:49:52.528189+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `854dded37924f5f100aeb580049cc9ed6a491a35cc9b93ff97b1b96a83fc0a0e`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **98** files in the active engineering surface
- **52** active source files
- **40** production source files
- **12** test source files
- **21** active documentation files
- **2,640** production nonblank physical source lines
- **335** test nonblank physical source lines
- **2** schema-related files
- **29** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 44 | 44 | 2,666 | 0 |
| test | 12 | 12 | 335 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 188 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 18 | 18 | 447 | 0 |
| content | 15 | 15 | 2,012 | 0 |
| configuration | 7 | 4 | 154 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,001** nonblank text lines
- Unique application + test candidates (within this project): **3,001** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,966 | 2,966 |
| Batch | 23 | 23 |
| Shell | 12 | 12 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,963 |
| Shell | 12 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 19 | 19 | 0 | 1,138 |
| `levelupdiag_core` | 12 | 12 | 0 | 669 |
| `(root)` | 22 | 5 | 5 | 533 |
| `tests` | 12 | 12 | 0 | 335 |
| `probes` | 2 | 2 | 0 | 159 |
| `tools` | 2 | 2 | 0 | 141 |
| `docs` | 14 | 0 | 14 | 0 |
| `sample-results` | 12 | 0 | 2 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **204**
- Median cyclomatic complexity (CCN): **3.5**
- 95th percentile CCN: **46.95**
- Maximum CCN: **105**
- Functions with CCN > 15: **41**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **29** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **98** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T14:49:52.403963+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
