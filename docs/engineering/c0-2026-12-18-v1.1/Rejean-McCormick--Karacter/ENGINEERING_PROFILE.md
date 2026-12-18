# Rejean-McCormick/Karacter

- Profil genere : 2026-12-18T14:40:29.015909+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `dba65cb68ae7f29d5ceae7bb544e32f594e695700642a9e5aa6dc0a5e7045eb8`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **229** files in the active engineering surface
- **36** active source files
- **26** production source files
- **10** test source files
- **183** active documentation files
- **8,883** production nonblank physical source lines
- **370** test nonblank physical source lines
- **21** schema-related files

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 27 | 27 | 9,443 | 0 |
| test | 10 | 10 | 370 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 228 | 0 |
| archive | 1 | 1 | 6 | 0 |
| documentation | 156 | 156 | 17,211 | 0 |
| content | 8 | 8 | 16,252 | 0 |
| configuration | 24 | 22 | 1,352 | 0 |
| asset | 2 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 1 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **9,813** nonblank text lines
- Unique application + test candidates (within this project): **9,813** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 8,768 | 8,768 |
| Python | 704 | 704 |
| CSS | 281 | 281 |
| HTML | 60 | 60 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 8,768 |
| CSS | 281 |
| Python | 144 |
| HTML | 60 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 20 | 20 | 0 | 8,013 |
| `legacy_v5` | 27 | 5 | 21 | 864 |
| `tests` | 10 | 10 | 0 | 370 |
| `(root)` | 9 | 1 | 4 | 6 |
| `docs` | 119 | 0 | 119 | 0 |
| `fiches` | 39 | 0 | 39 | 0 |
| `data` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `assets` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **358**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **15.15**
- Maximum CCN: **182**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-001_POLARITY_SEMANTICS.md`, `docs/decisions/ADR-002_EXPLAINABLE_SIMULATIONS.md`, `docs/decisions/ADR-003_LOCAL_FIRST_AND_FORMATS.md` (+1 more)
- **CI configuration** — configured/detected via `.github/workflows/test.yml`
- **Machine-readable schemas** — configured/detected via `docs/schemas/README.md`, `docs/schemas/backup.schema.json`, `docs/schemas/character.schema.json` (+18 more)

## Analysis Scope

- Active surface: **229** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:40:28.835881+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
