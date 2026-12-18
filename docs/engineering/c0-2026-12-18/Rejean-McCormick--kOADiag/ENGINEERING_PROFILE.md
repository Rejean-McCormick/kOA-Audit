# Rejean-McCormick/kOADiag

- Profil genere : 2026-12-18T02:08:05.238800+00:00
- SHA-256 du rapport original : `7f33c36298b652d76b916b18292962f78449f087d553bc481071eccbf0041e1a`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **248** files in the active engineering surface
- **117** active source files
- **78** production source files
- **39** test source files
- **90** active documentation files
- **12,644** production nonblank physical source lines
- **3,246** test nonblank physical source lines
- **12** schema-related files
- **1** probable HTTP route declarations *(medium-confidence framework scan)*
- **295** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 15,890 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `koa_ecosystem_diag` | 84 | 71 | 0 | 12,162 |
| `tests` | 38 | 38 | 0 | 3,166 |
| `.koa-diag-v570-backups` | 4 | 2 | 0 | 226 |
| `.koa-diag-v561-backups` | 4 | 2 | 0 | 198 |
| `docs` | 57 | 1 | 57 | 83 |
| `tools` | 1 | 1 | 0 | 44 |
| `(root)` | 47 | 1 | 31 | 9 |
| `.koa-diag-v560-backups` | 3 | 1 | 0 | 2 |
| `qualification-docs` | 6 | 0 | 2 | 0 |
| `assets` | 4 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,184**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **47.85**
- Maximum CCN: **586**
- Functions with CCN > 15: **201**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **295** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `docs/koa-alignment-design/schemas/baseline.schema.json`, `docs/koa-alignment-design/schemas/dependencies.schema.json`, `docs/koa-alignment-design/schemas/inventory.schema.json` (+9 more)

## Analysis Scope

- Active surface: **248** files
- Excluded `diagnostic-evidence`: **1,799** files
- Excluded `local-ignore`: **36** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:08:04.991364+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
