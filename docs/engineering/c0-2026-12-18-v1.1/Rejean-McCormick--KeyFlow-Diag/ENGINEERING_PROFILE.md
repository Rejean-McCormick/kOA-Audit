# Rejean-McCormick/KeyFlow-Diag

- Profil genere : 2026-12-18T14:48:21.713817+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `604d0dc8adeaa867608b02379845f82b6b27bfa5769cdf6e7c38057835556418`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **38** files in the active engineering surface
- **24** active source files
- **23** production source files
- **1** test source files
- **5** active documentation files
- **1,011** production nonblank physical source lines
- **41** test nonblank physical source lines
- **2** schema-related files
- **6** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 27 | 27 | 1,722 | 0 |
| test | 1 | 1 | 41 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 5 | 5 | 118 | 0 |
| content | 2 | 2 | 227 | 0 |
| configuration | 3 | 2 | 83 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **1,763** nonblank text lines
- Unique application + test candidates (within this project): **1,763** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,670 | 1,670 |
| Batch | 93 | 93 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,052 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 12 | 12 | 0 | 744 |
| `levels` | 10 | 10 | 0 | 257 |
| `tests` | 1 | 1 | 0 | 41 |
| `(root)` | 9 | 1 | 1 | 10 |
| `docs` | 4 | 0 | 4 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **81**
- Median cyclomatic complexity (CCN): **6**
- 95th percentile CCN: **23**
- Maximum CCN: **72**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **6** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **38** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:48:21.635886+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
