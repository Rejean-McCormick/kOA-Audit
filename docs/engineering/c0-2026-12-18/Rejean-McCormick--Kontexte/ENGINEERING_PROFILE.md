# Rejean-McCormick/Kontexte

- Profil genere : 2026-12-18T02:09:35.360976+00:00
- SHA-256 du rapport original : `b3c68b6b3c18ce54f7653e75bff6f480b6e10846f085b53b7f4d67571fa22148`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **295** files in the active engineering surface
- **85** active source files
- **72** production source files
- **13** test source files
- **92** active documentation files
- **2,084** production nonblank physical source lines
- **731** test nonblank physical source lines
- **11** schema-related files
- **107** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,604 |
| HTML | 125 |
| JavaScript | 38 |
| PowerShell | 24 |
| Shell | 23 |
| CSS | 1 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 22 | 22 | 0 | 1,410 |
| `tests` | 12 | 12 | 0 | 658 |
| `tools` | 11 | 8 | 2 | 620 |
| `docs` | 55 | 1 | 55 | 68 |
| `examples` | 48 | 40 | 0 | 40 |
| `(root)` | 25 | 2 | 8 | 19 |
| `data` | 71 | 0 | 0 | 0 |
| `wiki` | 26 | 0 | 26 | 0 |
| `integrations` | 17 | 0 | 0 | 0 |
| `schemas` | 5 | 0 | 1 | 0 |
| `teacher-only` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **241**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **27**
- Maximum CCN: **79**
- Functions with CCN > 15: **29**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **107** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-001-ORGO-CANONIQUE.md`
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `docs/ekole-orgo/annexes/schemas/EKOLE_CURRICULUM_MAP_V1.schema.json`, `docs/ekole-orgo/annexes/schemas/EKOLE_LEARNING_EVENT_V1.schema.json`, `docs/ekole-orgo/annexes/schemas/EKOLE_MISSION_FRAME_V1.schema.json` (+6 more)

## Analysis Scope

- Active surface: **295** files
- Excluded `local-ignore`: **1** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:09:35.253989+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
