# Rejean-McCormick/Kristal-Framework

- Profil genere : 2026-12-18T14:43:37.683739+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `44a60f3cb47d594e279ccdcd8a5835d892798f152d15fd1bd3067c6a448abb46`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **655** files in the active engineering surface
- **82** active source files
- **64** production source files
- **18** test source files
- **313** active documentation files
- **8,670** production nonblank physical source lines
- **1,520** test nonblank physical source lines
- **3** migration-related files
- **77** schema-related files
- **100** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 36 | 36 | 6,107 | 0 |
| test | 12 | 12 | 1,064 | 0 |
| review | 36 | 36 | 3,038 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 621 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 311 | 311 | 32,372 | 0 |
| content | 158 | 158 | 29,521 | 0 |
| configuration | 95 | 90 | 24,401 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 6 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **7,171** nonblank text lines
- Unique application + test candidates (within this project): **7,171** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 6,707 | 6,707 |
| HTML | 387 | 387 |
| JavaScript | 61 | 61 |
| Batch | 16 | 16 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 6,704 |
| JavaScript | 3,099 |
| HTML | 387 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 55 | 42 | 6 | 7,062 |
| `reference` | 44 | 36 | 4 | 3,038 |
| `tests` | 4 | 4 | 0 | 90 |
| `spec` | 241 | 0 | 201 | 0 |
| `examples` | 64 | 0 | 1 | 0 |
| `tck` | 62 | 0 | 9 | 0 |
| `schemas` | 52 | 0 | 4 | 0 |
| `docs` | 49 | 0 | 49 | 0 |
| `profiles` | 24 | 0 | 3 | 0 |
| `history` | 23 | 0 | 23 | 0 |
| `(root)` | 14 | 0 | 7 | 0 |
| `contracts` | 12 | 0 | 0 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `.github` | 3 | 0 | 1 | 0 |
| `migration` | 3 | 0 | 3 | 0 |

## Complexity

- Functions analyzed by Lizard: **912**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **32.45**
- Maximum CCN: **331**
- Functions with CCN > 15: **99**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **100** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/release-qualification.yml`
- **Machine-readable schemas** — configured/detected via `profiles/github/schemas/kristal-github-binding.schema.json`, `profiles/github/schemas/kristal-github-collection-index.schema.json`, `profiles/github/schemas/kristal-github-read-surface.schema.json` (+27 more)

## Analysis Scope

- Active surface: **655** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:43:37.475974+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
