# Rejean-McCormick/SemantiK_Runtime_Orchestrator

- Profil genere : 2026-12-18T14:47:06.430545+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `e482ca1fe18c795b8f5307585e6610613d5a04f3d6d5753b89078248396ebd90`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **90** files in the active engineering surface
- **42** active source files
- **24** production source files
- **18** test source files
- **31** active documentation files
- **1,807** production nonblank physical source lines
- **496** test nonblank physical source lines
- **5** schema-related files
- **49** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 24 | 24 | 1,807 | 0 |
| test | 18 | 18 | 496 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 122 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 29 | 29 | 508 | 0 |
| content | 7 | 7 | 311 | 0 |
| configuration | 7 | 5 | 533 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 3 | 0 | 0 | 0 |
| excluded | 218 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,303** nonblank text lines
- Unique application + test candidates (within this project): **2,303** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,303 | 2,303 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,303 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 23 | 17 | 5 | 1,471 |
| `tests` | 18 | 18 | 0 | 496 |
| `tools` | 4 | 4 | 0 | 224 |
| `integrations` | 9 | 3 | 2 | 112 |
| `(root)` | 15 | 0 | 9 | 0 |
| `docs` | 15 | 0 | 15 | 0 |
| `examples` | 3 | 0 | 0 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `interop` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **166**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **27.5**
- Maximum CCN: **77**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **49** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `schemas/orchestrator-config.schema.json`, `schemas/transaction-report.schema.json`

## Analysis Scope

- Active surface: **90** files
- Excluded `local-ignore`: **216** files
- Excluded `snapshot-noise`: **2** files
- Pruned dependency/cache/generated directories: **29**

## Measurement Notes

- Generated: `2026-12-18T14:47:06.130832+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
