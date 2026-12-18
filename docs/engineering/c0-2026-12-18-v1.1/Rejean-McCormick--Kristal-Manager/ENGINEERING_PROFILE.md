# Rejean-McCormick/Kristal-Manager

- Profil genere : 2026-12-18T14:43:48.884314+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `5c3cbba8718367f7310e2d7a503183a04c0392313a737632bf199e52d78e3d75`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **965** files in the active engineering surface
- **206** active source files
- **135** production source files
- **71** test source files
- **354** active documentation files
- **27,080** production nonblank physical source lines
- **6,212** test nonblank physical source lines
- **104** schema-related files
- **527** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 144 | 144 | 27,395 | 0 |
| test | 71 | 71 | 6,212 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 872 | 0 |
| archive | 2 | 2 | 343 | 0 |
| documentation | 351 | 340 | 14,867 | 11 |
| content | 267 | 266 | 413,123 | 1 |
| configuration | 116 | 112 | 17,214 | 1 |
| asset | 6 | 0 | 0 | 0 |
| other | 6 | 0 | 0 | 0 |
| excluded | 1,680 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **33,607** nonblank text lines
- Unique application + test candidates (within this project): **33,603** nonblank text lines
- Exact duplicate candidate lines removed: **4**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 32,265 | 32,261 |
| HTML | 720 | 720 |
| JavaScript | 531 | 531 |
| Batch | 91 | 91 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 32,041 |
| HTML | 720 |
| JavaScript | 531 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristal_manager` | 125 | 86 | 1 | 18,563 |
| `tests` | 70 | 70 | 0 | 6,171 |
| `tools` | 285 | 36 | 10 | 5,417 |
| `koa_upgrade_runs` | 337 | 7 | 226 | 2,282 |
| `koa_upgrade` | 7 | 6 | 0 | 788 |
| `(root)` | 24 | 1 | 8 | 71 |
| `docs` | 108 | 0 | 108 | 0 |
| `data` | 5 | 0 | 0 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,185**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **45**
- Maximum CCN: **529**
- Functions with CCN > 15: **343**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **527** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/external-source-library/evidence/workspace-reconciliation-20261003/02/ame-artificielle-pyproject/pyproject.toml`, `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/external-source-library/evidence/workspace-reconciliation-20261003/02/astro-signals-pyproject/pyproject.toml`, `pyproject.toml`
- **Linting** — configured/detected via `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/external-source-library/evidence/workspace-reconciliation-20261003/02/astro-signals-pyproject/pyproject.toml`
- **Machine-readable schemas** — configured/detected via `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/knowledge-base/schemas/kristal-state.schema.json`, `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/knowledge-base/schemas/relations.schema.json`, `tools/KristalDiag/kristaldiag/resources/baseline/9.0.0-draft.1/schemas/v6/kristal-state.schema.json` (+27 more)

## Analysis Scope

- Active surface: **965** files
- Excluded `local-ignore`: **1,678** files
- Excluded `source-dump`: **2** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T14:43:48.558391+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
