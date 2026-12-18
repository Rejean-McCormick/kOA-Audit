# LocalSnapshot/UCKK_SecurityDiag

- Profil genere : 2026-12-18T14:47:38.333252+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `7456b92b10f61208271a7bc25809b9aecf038dcc688e5e5861a2dc814e577f85`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **61** files in the active engineering surface
- **35** active source files
- **31** production source files
- **4** test source files
- **13** active documentation files
- **2,204** production nonblank physical source lines
- **70** test nonblank physical source lines
- **2** schema-related files
- **9** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 34 | 34 | 3,146 | 0 |
| test | 4 | 4 | 70 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 54 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 12 | 12 | 279 | 0 |
| content | 5 | 5 | 606 | 0 |
| configuration | 5 | 4 | 110 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,216** nonblank text lines
- Unique application + test candidates (within this project): **3,216** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,198 | 3,198 |
| PowerShell | 7 | 7 |
| Batch | 6 | 6 |
| Shell | 5 | 5 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,262 |
| PowerShell | 7 |
| Shell | 5 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 13 | 13 | 0 | 1,469 |
| `securitydiag_core` | 15 | 15 | 0 | 713 |
| `tests` | 4 | 4 | 0 | 70 |
| `(root)` | 17 | 3 | 5 | 22 |
| `docs` | 7 | 0 | 7 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `templates` | 2 | 0 | 1 | 0 |
| `attestations` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **121**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **87**
- Maximum CCN: **132**
- Functions with CCN > 15: **35**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **9** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **61** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:47:38.296813+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
