# Rejean-McCormick/Khorus

- Profil genere : 2026-12-18T14:48:24.481068+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `842fd7a31a8d8b1ae7d3aa5481599f669e4052ff113a55380d5307532f09d2ab`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **215** files in the active engineering surface
- **102** active source files
- **80** production source files
- **22** test source files
- **99** active documentation files
- **3,545** production nonblank physical source lines
- **486** test nonblank physical source lines
- **1** schema-related files

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 80 | 80 | 3,673 | 0 |
| test | 22 | 22 | 486 | 0 |
| review | 1 | 1 | 73 | 0 |
| third_party | 3 | 3 | 492 | 0 |
| generated | 1 | 1 | 259 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 89 | 89 | 8,054 | 0 |
| content | 8 | 8 | 1,301 | 0 |
| configuration | 5 | 4 | 355 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 5 | 0 | 0 | 0 |
| excluded | 20 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **4,159** nonblank text lines
- Unique application + test candidates (within this project): **4,159** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| TypeScript | 2,110 | 2,110 |
| Python | 1,150 | 1,150 |
| JavaScript | 567 | 567 |
| CSS | 185 | 185 |
| Batch | 123 | 123 |
| HTML | 24 | 24 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 2,183 |
| JavaScript | 1,049 |
| Python | 590 |
| CSS | 185 |
| HTML | 24 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 38 | 38 | 0 | 2,110 |
| `public` | 19 | 14 | 2 | 760 |
| `tools` | 29 | 28 | 0 | 651 |
| `tests` | 21 | 21 | 0 | 437 |
| `docs` | 89 | 1 | 89 | 73 |
| `(root)` | 17 | 0 | 8 | 0 |
| `fixtures` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,183**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **20.9**
- Maximum CCN: **847**
- Functions with CCN > 15: **89**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/001-local-first.md`, `docs/adr/002-audio-clock.md`, `docs/adr/003-scoring.md` (+3 more)
- **Static typing** — configured/detected via `tsconfig.json`

## Analysis Scope

- Active surface: **215** files
- Excluded `dependency-lock`: **1** files
- Excluded `generated-file`: **2** files
- Excluded `local-ignore`: **17** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:48:24.128928+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
