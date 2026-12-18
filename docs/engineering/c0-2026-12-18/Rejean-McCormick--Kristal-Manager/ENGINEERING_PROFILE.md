# Rejean-McCormick/Kristal-Manager

- Profil genere : 2026-12-18T02:09:53.171172+00:00
- SHA-256 du rapport original : `40c6739bd7e61368674dc8b027faae141daae3f06e941bb490047b8bcf8d8f14`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **960** files in the active engineering surface
- **203** active source files
- **133** production source files
- **70** test source files
- **353** active documentation files
- **26,448** production nonblank physical source lines
- **5,992** test nonblank physical source lines
- **104** schema-related files
- **515** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 31,189 |
| HTML | 720 |
| JavaScript | 531 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristal_manager` | 122 | 84 | 1 | 17,931 |
| `tests` | 69 | 69 | 0 | 5,951 |
| `tools` | 285 | 36 | 10 | 5,417 |
| `koa_upgrade_runs` | 337 | 7 | 226 | 2,282 |
| `koa_upgrade` | 7 | 6 | 0 | 788 |
| `(root)` | 24 | 1 | 8 | 71 |
| `docs` | 107 | 0 | 107 | 0 |
| `data` | 5 | 0 | 0 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,119**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **47.1**
- Maximum CCN: **529**
- Functions with CCN > 15: **339**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **515** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/external-source-library/evidence/workspace-reconciliation-20261003/02/ame-artificielle-pyproject/pyproject.toml`, `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/external-source-library/evidence/workspace-reconciliation-20261003/02/astro-signals-pyproject/pyproject.toml`, `pyproject.toml`
- **Linting** — configured/detected via `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/external-source-library/evidence/workspace-reconciliation-20261003/02/astro-signals-pyproject/pyproject.toml`
- **Machine-readable schemas** — configured/detected via `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/knowledge-base/schemas/kristal-state.schema.json`, `koa_upgrade_runs/runs/run-20261120T012750607983Z/staging/Kristal-kOA-Ecosystem/knowledge-base/schemas/relations.schema.json`, `tools/KristalDiag/kristaldiag/resources/baseline/9.0.0-draft.1/schemas/v6/kristal-state.schema.json` (+27 more)

## Analysis Scope

- Active surface: **960** files
- Excluded `local-ignore`: **1,678** files
- Excluded `source-dump`: **2** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:09:52.897046+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
