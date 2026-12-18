# Rejean-McCormick/Grammatical-Framework-audit

- Profil genere : 2026-12-18T14:47:45.139483+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `858feb454272149c4bd1e17e1ad694ab8b56f226cc0390959826910a431af882`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **45** files in the active engineering surface
- **39** active source files
- **34** production source files
- **5** test source files
- **1** active documentation files
- **6,716** production nonblank physical source lines
- **1,418** test nonblank physical source lines
- **32** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 36 | 36 | 6,973 | 0 |
| test | 5 | 5 | 1,418 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 1 | 1 | 239 | 0 |
| content | 1 | 1 | 22 | 0 |
| configuration | 2 | 1 | 53 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **8,391** nonblank text lines
- Unique application + test candidates (within this project): **8,391** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 8,134 | 8,134 |
| Batch | 257 | 257 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,134 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `app` | 33 | 33 | 0 | 6,562 |
| `tests` | 5 | 5 | 0 | 1,418 |
| `(root)` | 7 | 1 | 1 | 154 |

## Complexity

- Functions analyzed by Lizard: **491**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **21**
- Maximum CCN: **128**
- Functions with CCN > 15: **35**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **32** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **Linting** — configured/detected via `pyproject.toml`
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **45** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:47:45.106414+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
