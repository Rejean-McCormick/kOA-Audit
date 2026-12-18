# Rejean-McCormick/Spek

- Profil genere : 2026-12-18T14:47:19.226593+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `a84eebae22f7207e1900776e660b9366ea8eba225622bd1056ff6cad8cd1c109`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **532** files in the active engineering surface
- **120** active source files
- **78** production source files
- **42** test source files
- **147** active documentation files
- **11,892** production nonblank physical source lines
- **3,502** test nonblank physical source lines
- **3** schema-related files
- **324** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 92 | 92 | 10,942 | 0 |
| test | 42 | 42 | 3,502 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 417 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 139 | 139 | 6,516 | 0 |
| content | 231 | 231 | 80,112 | 0 |
| configuration | 13 | 9 | 466 | 0 |
| asset | 8 | 0 | 0 | 0 |
| other | 6 | 0 | 0 | 0 |
| excluded | 17 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **14,444** nonblank text lines
- Unique application + test candidates (within this project): **14,158** nonblank text lines
- Exact duplicate candidate lines removed: **286**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 13,640 | 13,640 |
| HTML | 574 | 288 |
| Batch | 148 | 148 |
| PowerShell | 41 | 41 |
| Shell | 41 | 41 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 12,654 |
| HTML | 2,658 |
| PowerShell | 41 |
| Shell | 41 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `spek` | 41 | 41 | 0 | 6,192 |
| `tests` | 42 | 42 | 0 | 3,502 |
| `scripts` | 15 | 14 | 0 | 2,534 |
| `template_library` | 112 | 3 | 6 | 2,081 |
| `dist-spek-launcher` | 16 | 4 | 0 | 286 |
| `dist-education` | 14 | 4 | 0 | 286 |
| `pilotes_prives` | 70 | 6 | 2 | 280 |
| `integrations` | 10 | 3 | 2 | 127 |
| `tools` | 1 | 1 | 0 | 66 |
| `(root)` | 34 | 1 | 16 | 37 |
| `docs` | 92 | 1 | 92 | 3 |
| `layouts` | 27 | 0 | 0 | 0 |
| `wiki` | 27 | 0 | 27 | 0 |
| `examples` | 21 | 0 | 1 | 0 |
| `.github` | 5 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **846**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **39**
- Maximum CCN: **223**
- Functions with CCN > 15: **119**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **324** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/publish.yml`, `.github/workflows/quality.yml`

## Analysis Scope

- Active surface: **532** files
- Excluded `local-ignore`: **17** files
- Pruned dependency/cache/generated directories: **12**

## Measurement Notes

- Generated: `2026-12-18T14:47:18.830539+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
