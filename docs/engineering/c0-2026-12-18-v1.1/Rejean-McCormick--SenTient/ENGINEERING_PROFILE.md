# Rejean-McCormick/SenTient

- Profil genere : 2026-12-18T14:47:11.553613+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `5adf092356be418036c97be0543b0578ba85c1b0d56bb0c91c1c7a7be455ab6d`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **559** files in the active engineering surface
- **259** active source files
- **244** production source files
- **15** test source files
- **39** active documentation files
- **43,787** production nonblank physical source lines
- **533** test nonblank physical source lines
- **26** schema-related files
- **33** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 245 | 245 | 43,817 | 0 |
| test | 14 | 14 | 531 | 0 |
| review | 1 | 1 | 2 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 37 | 37 | 1,635 | 0 |
| content | 143 | 142 | 41,319 | 0 |
| configuration | 43 | 32 | 1,335 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 76 | 0 | 0 | 0 |
| excluded | 41 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **44,348** nonblank text lines
- Unique application + test candidates (within this project): **44,326** nonblank text lines
- Exact duplicate candidate lines removed: **22**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 32,922 | 32,922 |
| Python | 3,745 | 3,745 |
| CSS | 3,425 | 3,425 |
| HTML | 2,859 | 2,837 |
| Java | 1,165 | 1,165 |
| PowerShell | 154 | 154 |
| SQL | 48 | 48 |
| Batch | 30 | 30 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 32,922 |
| Python | 3,745 |
| CSS | 3,425 |
| HTML | 2,859 |
| Java | 1,165 |
| PowerShell | 154 |
| SQL | 48 |
| Shell | 2 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `webapp` | 397 | 192 | 5 | 38,588 |
| `opentapioca` | 82 | 41 | 9 | 2,773 |
| `modules` | 7 | 6 | 0 | 884 |
| `src` | 8 | 6 | 1 | 815 |
| `(root)` | 20 | 8 | 3 | 750 |
| `extensions` | 3 | 3 | 0 | 281 |
| `evaluation` | 1 | 1 | 0 | 142 |
| `config` | 7 | 1 | 0 | 48 |
| `tests` | 1 | 1 | 0 | 39 |
| `Docs` | 18 | 0 | 18 | 0 |
| `server` | 4 | 0 | 0 | 0 |
| `solr` | 4 | 0 | 1 | 0 |
| `datasets` | 3 | 0 | 1 | 0 |
| `schemas` | 3 | 0 | 0 | 0 |
| `data` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,419**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **16**
- Maximum CCN: **1,326**
- Functions with CCN > 15: **122**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **33** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Containerization** — configured/detected via `Dockerfile.falcon`, `docker-compose.yml`, `opentapioca/Dockerfile`
- **Linting** — configured/detected via `webapp/extensions/database/.eslintrc.json`
- **Machine-readable schemas** — configured/detected via `schemas/api/reconciliation_protocol.json`, `schemas/data/feedback_correction.json`, `schemas/data/smart_cell.json`

## Analysis Scope

- Active surface: **559** files
- Excluded `generated-file`: **2** files
- Excluded `local-ignore`: **24** files
- Excluded `snapshot-noise`: **15** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:47:11.395910+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
