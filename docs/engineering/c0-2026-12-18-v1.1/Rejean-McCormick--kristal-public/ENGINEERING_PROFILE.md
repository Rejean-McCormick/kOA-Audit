# Rejean-McCormick/kristal-public

- Profil genere : 2026-12-18T14:44:16.256709+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `a752c3cb6a5fb593372814ddcbb7094a4eea94a151ffa3cb34d6560451c6d5cd`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **8,279** files in the active engineering surface
- **278** active source files
- **268** production source files
- **10** test source files
- **2,482** active documentation files
- **25,388** production nonblank physical source lines
- **658** test nonblank physical source lines
- **20** schema-related files
- **54** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 10 | 10 | 1,585 | 0 |
| test | 10 | 10 | 658 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 8,052 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 2,477 | 2,477 | 54,042 | 0 |
| content | 5,546 | 5,529 | 14,335,662 | 17 |
| configuration | 25 | 23 | 2,233 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 210 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,243** nonblank text lines
- Unique application + test candidates (within this project): **2,243** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,243 | 2,243 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| HTML | 23,803 |
| Python | 2,243 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristals` | 8,221 | 258 | 2,458 | 23,803 |
| `tools` | 10 | 10 | 0 | 1,585 |
| `tests` | 10 | 10 | 0 | 658 |
| `docs` | 18 | 0 | 18 | 0 |
| `(root)` | 8 | 0 | 5 | 0 |
| `.kristal` | 4 | 0 | 0 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `state` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **155**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **48.6**
- Maximum CCN: **160**
- Functions with CCN > 15: **23**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **54** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/c3-regression-tests.yml`, `.github/workflows/kristal-publish.yml`, `.github/workflows/kristal-qualify.yml`
- **Machine-readable schemas** — configured/detected via `kristals/mechanicalengineering/schemas/mechanical-study.schema.json`, `kristals/prime-numbers/schemas/v6/kristal-state.schema.json`, `kristals/prime-numbers/schemas/v7/kristal-v7-extension.schema.json` (+17 more)

## Analysis Scope

- Active surface: **8,279** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:44:15.249230+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
