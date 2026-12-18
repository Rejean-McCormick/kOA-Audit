# Rejean-McCormick/Arketype

- Profil genere : 2026-12-18T14:35:59.106102+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `016674abacd91bdade4397a8d6025620b9f722844b63ba4e226c6ac13ea39234`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **868** files in the active engineering surface
- **53** active source files
- **38** production source files
- **15** test source files
- **410** active documentation files
- **48,474** production nonblank physical source lines
- **1,051** test nonblank physical source lines
- **7** schema-related files
- **118** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 39 | 39 | 48,484 | 0 |
| test | 15 | 15 | 1,051 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 920 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 409 | 409 | 4,787 | 0 |
| content | 264 | 264 | 18,310 | 0 |
| configuration | 37 | 16 | 2,614 | 0 |
| asset | 7 | 0 | 0 | 0 |
| other | 96 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **49,535** nonblank text lines
- Unique application + test candidates (within this project): **9,407** nonblank text lines
- Exact duplicate candidate lines removed: **40,128**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 49,137 | 9,009 |
| HTML | 398 | 398 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 49,127 |
| HTML | 398 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `modeles` | 651 | 19 | 325 | 40,128 |
| `outils` | 24 | 3 | 9 | 5,599 |
| `(root)` | 26 | 10 | 9 | 1,960 |
| `tests` | 15 | 15 | 0 | 1,051 |
| `catalogue` | 8 | 4 | 0 | 663 |
| `contracts` | 15 | 1 | 3 | 83 |
| `tools` | 1 | 1 | 0 | 41 |
| `docs` | 33 | 0 | 33 | 0 |
| `wiki` | 32 | 0 | 31 | 0 |
| `assemblages` | 27 | 0 | 0 | 0 |
| `archetypes` | 19 | 0 | 0 | 0 |
| `inventaires` | 6 | 0 | 0 | 0 |
| `schemas` | 4 | 0 | 0 | 0 |
| `examples` | 3 | 0 | 0 | 0 |
| `assets` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **508**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **35.65**
- Maximum CCN: **1,004**
- Functions with CCN > 15: **66**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **118** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`
- **Machine-readable schemas** — configured/detected via `schemas/archetype.schema.json`, `schemas/arketype.scope-guidance.schema.json`, `schemas/assembly-recipe.schema.json` (+1 more)

## Analysis Scope

- Active surface: **868** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **24**

## Measurement Notes

- Generated: `2026-12-18T14:35:58.825977+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
