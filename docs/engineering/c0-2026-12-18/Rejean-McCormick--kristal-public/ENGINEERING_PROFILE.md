# Rejean-McCormick/kristal-public

- Profil genere : 2026-12-18T02:10:05.239581+00:00
- SHA-256 du rapport original : `5a1c9cd86e815752bf4e43762b81b07359c1e2fce1b342763b561cd7ff0b8c46`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **8,279** files in the active engineering surface
- **278** active source files
- **268** production source files
- **10** test source files
- **2,482** active documentation files
- **25,388** production nonblank physical source lines
- **658** test nonblank physical source lines
- **20** schema-related files
- **54** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| HTML | 23,803 |
| Python | 2,243 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristals` | 8,221 | 258 | 2,458 | 23,803 |
| `tools` | 10 | 10 | 0 | 1,585 |
| `tests` | 10 | 10 | 0 | 658 |
| `docs` | 18 | 0 | 18 | 0 |
| `(root)` | 8 | 0 | 5 | 0 |
| `.kristal` | 4 | 0 | 0 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `state` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **155**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **48.6**
- Maximum CCN: **160**
- Functions with CCN > 15: **23**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **54** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/c3-regression-tests.yml`, `.github/workflows/kristal-publish.yml`, `.github/workflows/kristal-qualify.yml`
- **Machine-readable schemas** — configured/detected via `kristals/mechanicalengineering/schemas/mechanical-study.schema.json`, `kristals/prime-numbers/schemas/v6/kristal-state.schema.json`, `kristals/prime-numbers/schemas/v7/kristal-v7-extension.schema.json` (+17 more)

## Analysis Scope

- Active surface: **8,279** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T02:10:04.478052+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
