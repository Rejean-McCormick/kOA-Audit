# Rejean-McCormick/Kin-City

- Profil genere : 2026-12-18T14:48:27.964320+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `8e0bdeb428d2ae06cd87b4ff4d5af40547ace22cd8402fdb4194eeda39d3811e`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **841** files in the active engineering surface
- **82** active source files
- **53** production source files
- **29** test source files
- **266** active documentation files
- **3,609** production nonblank physical source lines
- **2,012** test nonblank physical source lines
- **13** schema-related files
- **267** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 313 | 313 | 99,923 | 0 |
| test | 29 | 29 | 2,012 | 0 |
| review | 1 | 1 | 49 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 381 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 238 | 238 | 6,786 | 0 |
| content | 73 | 73 | 31,917 | 0 |
| configuration | 30 | 28 | 1,416 | 0 |
| asset | 133 | 0 | 0 | 0 |
| other | 23 | 0 | 0 | 0 |
| excluded | 13 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **101,935** nonblank text lines
- Unique application + test candidates (within this project): **101,935** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Luau | 95,803 | 95,803 |
| Python | 6,052 | 6,052 |
| HTML | 80 | 80 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,541 |
| HTML | 80 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 44 | 39 | 1 | 2,806 |
| `tests` | 22 | 21 | 0 | 1,297 |
| `contrib` | 98 | 17 | 36 | 1,289 |
| `assets` | 155 | 2 | 8 | 115 |
| `reference_KC34` | 19 | 2 | 13 | 65 |
| `docs` | 190 | 1 | 190 | 49 |
| `src` | 222 | 0 | 0 | 0 |
| `(root)` | 22 | 0 | 15 | 0 |
| `catalog` | 21 | 0 | 1 | 0 |
| `schemas` | 12 | 0 | 0 | 0 |
| `config` | 10 | 0 | 0 | 0 |
| `inputs` | 8 | 0 | 0 | 0 |
| `installer` | 5 | 0 | 0 | 0 |
| `releases` | 5 | 0 | 1 | 0 |
| `.github` | 4 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **496**
- Median cyclomatic complexity (CCN): **2.5**
- 95th percentile CCN: **29**
- Maximum CCN: **146**
- Functions with CCN > 15: **56**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **267** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/06-gouvernance/adr/001-clients-et-autonomie.md`, `docs/06-gouvernance/adr/002-generation-deterministe.md`, `docs/06-gouvernance/adr/003-portes-frontieres.md` (+21 more)
- **CI configuration** — configured/detected via `.github/workflows/b09-contract-lock.yml`, `.github/workflows/code-checks.yml`, `.github/workflows/docs-validation.yml`
- **Machine-readable schemas** — configured/detected via `schemas/assets.schema.json`, `schemas/buildings.schema.json`, `schemas/capabilities.schema.json` (+9 more)

## Analysis Scope

- Active surface: **841** files
- Excluded `local-ignore`: **13** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:48:27.712785+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
