# Rejean-McCormick/Kristal-Authoring-Kit

- Profil genere : 2026-12-18T14:43:34.316964+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `ae56dd79fce5f142a21953941bf731488fb7d9da63b74070eee4504c74399fd5`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **326** files in the active engineering surface
- **39** active source files
- **22** production source files
- **17** test source files
- **154** active documentation files
- **14,933** production nonblank physical source lines
- **1,854** test nonblank physical source lines
- **21** schema-related files
- **124** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 18 | 18 | 5,221 | 0 |
| test | 17 | 17 | 1,854 | 0 |
| review | 5 | 5 | 9,823 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 562 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 152 | 152 | 2,860 | 0 |
| content | 85 | 85 | 4,624 | 0 |
| configuration | 28 | 22 | 1,690 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 19 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **7,075** nonblank text lines
- Unique application + test candidates (within this project): **7,075** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 7,075 | 7,075 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 16,787 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `examples` | 176 | 5 | 76 | 9,823 |
| `tools` | 11 | 11 | 0 | 4,681 |
| `tests` | 17 | 17 | 0 | 1,854 |
| `scripts` | 6 | 6 | 0 | 429 |
| `docs` | 57 | 0 | 57 | 0 |
| `schemas` | 21 | 0 | 1 | 0 |
| `(root)` | 20 | 0 | 14 | 0 |
| `templates` | 9 | 0 | 4 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `contracts` | 1 | 0 | 0 | 0 |
| `validation` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **615**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **27**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **84**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **124** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/README.md`, `schemas/ai-coverage.schema.json`, `schemas/ai-index.schema.json` (+18 more)

## Analysis Scope

- Active surface: **326** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T14:43:34.143491+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
