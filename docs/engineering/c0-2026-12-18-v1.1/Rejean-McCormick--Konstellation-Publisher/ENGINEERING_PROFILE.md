# Rejean-McCormick/Konstellation-Publisher

- Profil genere : 2026-12-18T14:43:19.521180+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `f67c95ccb590d11c313cff7c5d9cc1b455e6f637deff971bb4c2c42f049b1865`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **44** files in the active engineering surface
- **11** active source files
- **5** production source files
- **6** test source files
- **22** active documentation files
- **651** production nonblank physical source lines
- **522** test nonblank physical source lines
- **33** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 7 | 7 | 1,051 | 0 |
| test | 6 | 6 | 522 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 41 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 20 | 20 | 473 | 0 |
| content | 5 | 5 | 494 | 0 |
| configuration | 4 | 1 | 44 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 22 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **1,573** nonblank text lines
- Unique application + test candidates (within this project): **1,573** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,559 | 1,559 |
| Batch | 14 | 14 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,173 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `(root)` | 16 | 5 | 5 | 651 |
| `tests` | 6 | 6 | 0 | 522 |
| `docs` | 16 | 0 | 16 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `templates` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **84**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **21.7**
- Maximum CCN: **70**
- Functions with CCN > 15: **11**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **33** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Containerization** — configured/detected via `templates/Dockerfile`, `templates/docker-compose.yml`

## Analysis Scope

- Active surface: **44** files
- Excluded `diagnostic-evidence`: **11** files
- Excluded `local-ignore`: **11** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:43:19.439863+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
