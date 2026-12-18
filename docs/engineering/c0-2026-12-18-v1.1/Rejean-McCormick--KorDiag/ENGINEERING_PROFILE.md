# Rejean-McCormick/KorDiag

- Profil genere : 2026-12-18T14:43:29.472674+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `d8f47247e3510124035fcf3aea643d10898c4f77306b742dbf2a07969ce6cbe5`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **151** files in the active engineering surface
- **38** active source files
- **34** production source files
- **4** test source files
- **16** active documentation files
- **3,013** production nonblank physical source lines
- **318** test nonblank physical source lines
- **3** schema-related files
- **33** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 42 | 42 | 3,644 | 0 |
| test | 4 | 4 | 318 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 16 | 16 | 443 | 0 |
| content | 61 | 61 | 4,073 | 0 |
| configuration | 4 | 4 | 76 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 24 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,962** nonblank text lines
- Unique application + test candidates (within this project): **3,256** nonblank text lines
- Exact duplicate candidate lines removed: **706**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,890 | 3,184 |
| Batch | 68 | 68 |
| Shell | 4 | 4 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,327 |
| Shell | 4 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kordiag_core` | 15 | 15 | 0 | 1,665 |
| `tools` | 8 | 5 | 2 | 899 |
| `levels` | 13 | 13 | 0 | 553 |
| `tests` | 3 | 3 | 0 | 207 |
| `(root)` | 21 | 2 | 5 | 7 |
| `.kordiag` | 81 | 0 | 2 | 0 |
| `docs` | 7 | 0 | 7 | 0 |
| `schemas` | 3 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **174**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **31.95**
- Maximum CCN: **81**
- Functions with CCN > 15: **28**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **33** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/qualification.schema.json`, `schemas/report.schema.json`, `schemas/summary.schema.json`

## Analysis Scope

- Active surface: **151** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:43:29.345873+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
