# Rejean-McCormick/Kontexte

- Profil genere : 2026-12-18T14:43:28.208310+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `1c83c5d77ae1171b2b4a9aea556196b4c466a2282c9763472b885743bf6fab16`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **295** files in the active engineering surface
- **85** active source files
- **72** production source files
- **13** test source files
- **92** active documentation files
- **2,084** production nonblank physical source lines
- **731** test nonblank physical source lines
- **11** schema-related files
- **107** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 40 | 40 | 2,658 | 0 |
| test | 14 | 14 | 745 | 0 |
| review | 40 | 40 | 40 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 481 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 80 | 80 | 2,599 | 0 |
| content | 105 | 105 | 31,015 | 0 |
| configuration | 13 | 11 | 1,056 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,403** nonblank text lines
- Unique application + test candidates (within this project): **3,254** nonblank text lines
- Exact duplicate candidate lines removed: **149**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,164 | 3,015 |
| Batch | 136 | 136 |
| JavaScript | 38 | 38 |
| PowerShell | 24 | 24 |
| Shell | 23 | 23 |
| HTML | 17 | 17 |
| CSS | 1 | 1 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,604 |
| HTML | 125 |
| JavaScript | 38 |
| PowerShell | 24 |
| Shell | 23 |
| CSS | 1 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 22 | 22 | 0 | 1,410 |
| `tests` | 12 | 12 | 0 | 658 |
| `tools` | 11 | 8 | 2 | 620 |
| `docs` | 55 | 1 | 55 | 68 |
| `examples` | 48 | 40 | 0 | 40 |
| `(root)` | 25 | 2 | 8 | 19 |
| `data` | 71 | 0 | 0 | 0 |
| `wiki` | 26 | 0 | 26 | 0 |
| `integrations` | 17 | 0 | 0 | 0 |
| `schemas` | 5 | 0 | 1 | 0 |
| `teacher-only` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **241**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **27**
- Maximum CCN: **79**
- Functions with CCN > 15: **29**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **107** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-001-ORGO-CANONIQUE.md`
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `docs/ekole-orgo/annexes/schemas/EKOLE_CURRICULUM_MAP_V1.schema.json`, `docs/ekole-orgo/annexes/schemas/EKOLE_LEARNING_EVENT_V1.schema.json`, `docs/ekole-orgo/annexes/schemas/EKOLE_MISSION_FRAME_V1.schema.json` (+6 more)

## Analysis Scope

- Active surface: **295** files
- Excluded `local-ignore`: **1** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:43:28.070068+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
