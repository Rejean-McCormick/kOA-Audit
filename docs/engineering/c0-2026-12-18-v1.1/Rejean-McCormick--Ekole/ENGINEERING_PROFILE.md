# Rejean-McCormick/Ekole

- Profil genere : 2026-12-18T14:36:57.641697+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b37972013078003a4d65d18600de751747a7e770660648233548f800117d1883`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **3,008** files in the active engineering surface
- **258** active source files
- **198** production source files
- **60** test source files
- **67** active documentation files
- **21,044** production nonblank physical source lines
- **3,842** test nonblank physical source lines
- **6** schema-related files
- **317** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 110 | 110 | 11,953 | 0 |
| test | 22 | 22 | 1,840 | 0 |
| review | 135 | 135 | 8,920 | 0 |
| third_party | 1 | 1 | 68 | 0 |
| generated | 2 | 2 | 427 | 0 |
| archive | 16 | 16 | 3,229 | 0 |
| documentation | 63 | 63 | 2,076 | 0 |
| content | 2,641 | 2,641 | 886,220 | 0 |
| configuration | 10 | 7 | 1,319 | 0 |
| asset | 6 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 6 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **13,793** nonblank text lines
- Unique application + test candidates (within this project): **13,444** nonblank text lines
- Exact duplicate candidate lines removed: **349**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 8,743 | 8,570 |
| JavaScript | 3,657 | 3,657 |
| CSS | 950 | 774 |
| Batch | 250 | 250 |
| HTML | 189 | 189 |
| Shell | 4 | 4 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 13,545 |
| JavaScript | 8,893 |
| CSS | 1,757 |
| HTML | 669 |
| PowerShell | 18 |
| Shell | 4 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `legacy` | 138 | 130 | 2 | 8,791 |
| `.ekole-sauvegardes` | 16 | 15 | 0 | 3,203 |
| `(root)` | 43 | 15 | 10 | 2,794 |
| `enseignant-app` | 49 | 33 | 1 | 2,669 |
| `outils` | 31 | 15 | 8 | 2,456 |
| `site` | 15 | 13 | 0 | 1,465 |
| `tests` | 16 | 16 | 0 | 1,356 |
| `tools` | 16 | 11 | 2 | 1,299 |
| `visite-client` | 6 | 3 | 1 | 473 |
| `tandem` | 4 | 3 | 0 | 236 |
| `ekole` | 6 | 4 | 0 | 144 |
| `banques` | 2,625 | 0 | 4 | 0 |
| `docs` | 39 | 0 | 39 | 0 |
| `contracts` | 2 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,698**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **34**
- Maximum CCN: **517**
- Functions with CCN > 15: **247**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **317** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **3,008** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **5** files
- Pruned dependency/cache/generated directories: **9**

## Measurement Notes

- Generated: `2026-12-18T14:36:57.342440+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
