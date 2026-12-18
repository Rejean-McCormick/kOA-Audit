# Rejean-McCormick/LattiK

- Profil genere : 2026-12-18T14:48:38.363527+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `09611624796dd39991581766cb987e83c38134cb763cd23d02014471e49452e9`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **61** files in the active engineering surface
- **9** active source files
- **7** production source files
- **2** test source files
- **34** active documentation files
- **559** production nonblank physical source lines
- **83** test nonblank physical source lines
- **5** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 8 | 8 | 1,119 | 0 |
| test | 2 | 2 | 83 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 34 | 34 | 655 | 0 |
| content | 10 | 10 | 290 | 0 |
| configuration | 5 | 1 | 27 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 1 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **1,202** nonblank text lines
- Unique application + test candidates (within this project): **1,202** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,036 | 1,036 |
| Shell | 94 | 94 |
| PowerShell | 72 | 72 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 476 |
| Shell | 94 |
| PowerShell | 72 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `engines` | 3 | 3 | 0 | 266 |
| `tools` | 2 | 2 | 0 | 184 |
| `infrastructure` | 11 | 2 | 0 | 109 |
| `tests` | 2 | 2 | 0 | 83 |
| `wiki` | 16 | 0 | 16 | 0 |
| `docs` | 14 | 0 | 14 | 0 |
| `(root)` | 7 | 0 | 4 | 0 |
| `examples` | 4 | 0 | 0 | 0 |
| `proposals` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **37**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **31.2**
- Maximum CCN: **52**
- Functions with CCN > 15: **4**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **5** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/0001-boundaries.md`
- **Containerization** — configured/detected via `infrastructure/hadoop/Dockerfile`, `infrastructure/hadoop/compose.yaml`

## Analysis Scope

- Active surface: **61** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:48:38.292023+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
