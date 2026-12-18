# Rejean-McCormick/Orgo

- Profil genere : 2026-12-18T14:46:52.524680+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `db39ff7152d88b10ea7e74b16a5e763891b0590a70fc18cb8adbaacafd858749`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,108** files in the active engineering surface
- **466** active source files
- **396** production source files
- **70** test source files
- **290** active documentation files
- **44,285** production nonblank physical source lines
- **6,500** test nonblank physical source lines
- **4** migration-related files
- **5** schema-related files
- **125** probable HTTP route declarations *(medium-confidence framework scan)*
- **683** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 440 | 440 | 45,260 | 0 |
| test | 72 | 72 | 6,512 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 273 | 273 | 18,940 | 0 |
| content | 154 | 154 | 26,158 | 0 |
| configuration | 20 | 15 | 1,219 | 0 |
| asset | 17 | 0 | 0 | 0 |
| other | 132 | 0 | 0 | 0 |
| excluded | 25 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **51,772** nonblank text lines
- Unique application + test candidates (within this project): **36,937** nonblank text lines
- Exact duplicate candidate lines removed: **14,835**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| TypeScript | 25,114 | 18,720 |
| Python | 17,036 | 10,135 |
| JavaScript | 4,402 | 3,022 |
| SQL | 2,060 | 1,913 |
| CSS | 1,435 | 1,435 |
| PowerShell | 1,167 | 1,167 |
| Batch | 539 | 526 |
| Shell | 19 | 19 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 25,114 |
| Python | 16,588 |
| JavaScript | 4,402 |
| SQL | 2,060 |
| CSS | 1,435 |
| PowerShell | 1,167 |
| Shell | 19 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `scripts` | 689 | 278 | 173 | 24,315 |
| `apps` | 142 | 126 | 2 | 20,906 |
| `tools` | 80 | 52 | 11 | 4,003 |
| `(root)` | 79 | 6 | 18 | 820 |
| `validation` | 12 | 4 | 5 | 741 |
| `docs` | 80 | 0 | 80 | 0 |
| `charters` | 19 | 0 | 0 | 0 |
| `.github` | 4 | 0 | 1 | 0 |
| `examples` | 3 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,842**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **20**
- Maximum CCN: **284**
- Functions with CCN > 15: **194**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **683** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/deep-qualification.yml`, `.github/workflows/levelupdiag.yml`
- **Containerization** — configured/detected via `apps/api/Dockerfile`, `apps/web/Dockerfile`, `docker-compose.yml`
- **Static typing** — configured/detected via `apps/api/tsconfig.json`, `apps/web/tsconfig.json`

## Analysis Scope

- Active surface: **1,108** files
- Excluded `archive-copy`: **1** files
- Excluded `dependency-lock`: **2** files
- Excluded `generated-file`: **1** files
- Excluded `local-ignore`: **17** files
- Excluded `private-local`: **4** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T14:46:50.753579+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
