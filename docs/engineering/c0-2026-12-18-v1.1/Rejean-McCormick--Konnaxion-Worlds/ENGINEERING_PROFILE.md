# Rejean-McCormick/Konnaxion-Worlds

- Profil genere : 2026-12-18T14:43:14.674439+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `30e8c7cef517cba156136b6ef33930deb3bdf6b1ef90d0b36ed87d86ea4fae96`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **554** files in the active engineering surface
- **85** active source files
- **70** production source files
- **15** test source files
- **169** active documentation files
- **8,969** production nonblank physical source lines
- **1,150** test nonblank physical source lines
- **5** migration-related files
- **1** schema-related files
- **38** probable HTTP route declarations *(medium-confidence framework scan)*
- **69** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 75 | 75 | 9,927 | 0 |
| test | 16 | 16 | 1,154 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 142 | 0 |
| archive | 2 | 2 | 333 | 0 |
| documentation | 165 | 165 | 9,870 | 0 |
| content | 284 | 284 | 160,936 | 0 |
| configuration | 8 | 5 | 143 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 3 | 0 | 0 | 0 |
| excluded | 7 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **11,081** nonblank text lines
- Unique application + test candidates (within this project): **10,802** nonblank text lines
- Exact duplicate candidate lines removed: **279**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 10,886 | 10,607 |
| PowerShell | 163 | 163 |
| Batch | 32 | 32 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 9,956 |
| PowerShell | 163 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `backend` | 88 | 73 | 7 | 9,176 |
| `tools` | 8 | 6 | 1 | 579 |
| `scripts` | 3 | 3 | 0 | 201 |
| `(root)` | 22 | 3 | 6 | 163 |
| `legacy-world-packs` | 218 | 0 | 99 | 0 |
| `universes` | 163 | 0 | 12 | 0 |
| `docs` | 44 | 0 | 44 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `examples` | 3 | 0 | 0 | 0 |
| `.koali-update-backups` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **481**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **27**
- Maximum CCN: **202**
- Functions with CCN > 15: **52**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **69** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/postgres-integration.yml`

## Analysis Scope

- Active surface: **554** files
- Excluded `local-ignore`: **2** files
- Excluded `private-local`: **4** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **14**

## Measurement Notes

- Generated: `2026-12-18T14:43:09.091877+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
