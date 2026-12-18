# Rejean-McCormick/EncyKlopedia

- Profil genere : 2026-12-18T14:37:01.460834+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `5178857fe06b02e5c1216746c438e09c0a95a6fe938019b9ae615490210cf3e9`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **237** files in the active engineering surface
- **141** active source files
- **94** production source files
- **47** test source files
- **82** active documentation files
- **9,616** production nonblank physical source lines
- **3,079** test nonblank physical source lines
- **372** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 94 | 94 | 9,970 | 0 |
| test | 47 | 47 | 3,079 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 4 | 4 | 328 | 0 |
| generated | 1 | 1 | 100 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 72 | 72 | 3,040 | 0 |
| content | 17 | 17 | 2,570 | 0 |
| configuration | 2 | 2 | 117 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **13,049** nonblank text lines
- Unique application + test candidates (within this project): **13,049** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 12,613 | 12,613 |
| HTML | 212 | 212 |
| PowerShell | 119 | 119 |
| Batch | 105 | 105 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 12,364 |
| HTML | 212 |
| PowerShell | 119 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `encyk_v10` | 58 | 56 | 1 | 6,285 |
| `tests` | 47 | 47 | 0 | 3,079 |
| `encyk_v9` | 28 | 27 | 1 | 2,889 |
| `tools` | 4 | 4 | 0 | 237 |
| `(root)` | 25 | 7 | 7 | 205 |
| `docs` | 73 | 0 | 73 | 0 |
| `references` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,161**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **53**
- Maximum CCN: **556**
- Functions with CCN > 15: **212**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **372** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **237** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:37:01.206634+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
