# Rejean-McCormick/kOA-Doc-Server

- Profil genere : 2026-12-18T14:47:42.719367+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4b84295439b79fe38266fa7a5596417a213a18a71dd04a36c5515a154bd34537`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **362** files in the active engineering surface
- **78** active source files
- **47** production source files
- **31** test source files
- **263** active documentation files
- **7,069** production nonblank physical source lines
- **2,964** test nonblank physical source lines
- **199** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 52 | 52 | 7,703 | 0 |
| test | 31 | 31 | 2,964 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 263 | 263 | 6,096 | 0 |
| content | 11 | 11 | 7,405 | 0 |
| configuration | 2 | 0 | 0 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 1 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **10,667** nonblank text lines
- Unique application + test candidates (within this project): **10,667** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 9,204 | 9,204 |
| JavaScript | 969 | 969 |
| HTML | 289 | 289 |
| CSS | 134 | 134 |
| Batch | 71 | 71 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,641 |
| JavaScript | 969 |
| HTML | 289 |
| CSS | 134 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `koa_docserver` | 23 | 23 | 0 | 4,569 |
| `tests` | 30 | 30 | 0 | 2,877 |
| `web` | 15 | 14 | 0 | 1,392 |
| `MULTiSmartDump` | 11 | 8 | 1 | 1,050 |
| `(root)` | 14 | 3 | 2 | 145 |
| `ai_corpus` | 250 | 0 | 246 | 0 |
| `docs` | 14 | 0 | 14 | 0 |
| `data` | 5 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **774**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **38.35**
- Maximum CCN: **392**
- Functions with CCN > 15: **96**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **199** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **362** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **7**

## Measurement Notes

- Generated: `2026-12-18T14:47:42.479640+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
