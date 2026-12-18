# Rejean-McCormick/KristalDiag

- Profil genere : 2026-12-18T14:44:18.220217+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `55f5c9c199039e290bda47837a58cd6aef391f655bcf00e0429c984782ea5cf6`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **199** files in the active engineering surface
- **56** active source files
- **44** production source files
- **12** test source files
- **31** active documentation files
- **275** production nonblank physical source lines
- **565** test nonblank physical source lines
- **43** schema-related files
- **51** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 44 | 44 | 275 | 0 |
| test | 12 | 12 | 565 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 369 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 30 | 30 | 821 | 0 |
| content | 64 | 64 | 5,548 | 0 |
| configuration | 48 | 46 | 6,893 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 176 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **840** nonblank text lines
- Unique application + test candidates (within this project): **840** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 840 | 840 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 840 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tests` | 12 | 12 | 0 | 565 |
| `scripts` | 7 | 7 | 0 | 176 |
| `levels` | 35 | 35 | 0 | 61 |
| `(root)` | 13 | 2 | 5 | 38 |
| `tck` | 48 | 0 | 1 | 0 |
| `contracts` | 38 | 0 | 1 | 0 |
| `docs` | 23 | 0 | 23 | 0 |
| `examples` | 14 | 0 | 0 | 0 |
| `schemas` | 6 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **122**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **11**
- Maximum CCN: **35**
- Functions with CCN > 15: **4**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **51** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/framework-release-audit.yml`
- **Machine-readable schemas** — configured/detected via `schemas/conformance-verdict.schema.json`, `schemas/driver.schema.json`, `schemas/implementation.schema.json` (+3 more)

## Analysis Scope

- Active surface: **199** files
- Excluded `local-ignore`: **176** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:44:18.060289+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
