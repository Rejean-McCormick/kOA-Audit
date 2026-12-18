# Rejean-McCormick/Inkuisite

- Profil genere : 2026-12-18T14:40:02.661315+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `74bc31324a5a201a6a20b4790d77b22e6e6a8d8f253f11d588da06a8e046c806`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **279** files in the active engineering surface
- **30** active source files
- **27** production source files
- **3** test source files
- **20** active documentation files
- **1,327** production nonblank physical source lines
- **319** test nonblank physical source lines
- **10** schema-related files
- **46** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 30 | 30 | 1,918 | 0 |
| test | 3 | 3 | 319 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 18 | 18 | 460 | 0 |
| content | 214 | 214 | 168,832 | 0 |
| configuration | 13 | 11 | 2,150 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,237** nonblank text lines
- Unique application + test candidates (within this project): **2,237** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,882 | 1,882 |
| CSS | 177 | 177 |
| JavaScript | 110 | 110 |
| HTML | 34 | 34 |
| Batch | 31 | 31 |
| PowerShell | 3 | 3 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,322 |
| CSS | 177 |
| JavaScript | 110 |
| HTML | 34 |
| PowerShell | 3 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `inkui` | 24 | 22 | 0 | 1,153 |
| `tests` | 3 | 3 | 0 | 319 |
| `tools` | 4 | 4 | 0 | 171 |
| `scripts` | 1 | 1 | 0 | 3 |
| `content` | 203 | 0 | 0 | 0 |
| `docs` | 14 | 0 | 14 | 0 |
| `(root)` | 11 | 0 | 4 | 0 |
| `examples` | 9 | 0 | 2 | 0 |
| `schemas` | 9 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **167**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **25.4**
- Maximum CCN: **60**
- Functions with CCN > 15: **14**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **46** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`
- **Machine-readable schemas** — configured/detected via `schemas/attempt.schema.json`, `schemas/bank.schema.json`, `schemas/blueprint.schema.json` (+6 more)

## Analysis Scope

- Active surface: **279** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:40:02.529147+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
