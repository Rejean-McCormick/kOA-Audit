# Rejean-McCormick/Konnaxion-Capsule-Manager

- Profil genere : 2026-12-18T02:09:17.066080+00:00
- SHA-256 du rapport original : `1dfe07d26c4748c80f50c2f3528cddf88e0a8acf028493db9039c1c9d699fc14`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **803** files in the active engineering surface
- **410** active source files
- **322** production source files
- **88** test source files
- **90** active documentation files
- **110,411** production nonblank physical source lines
- **17,033** test nonblank physical source lines
- **112** schema-related files
- **127** probable HTTP route declarations *(medium-confidence framework scan)*
- **893** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 125,261 |
| PowerShell | 1,500 |
| JavaScript | 683 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 466 | 180 | 33 | 38,098 |
| `kx_manager` | 81 | 80 | 0 | 31,923 |
| `kx_agent` | 46 | 46 | 0 | 26,715 |
| `tests` | 79 | 79 | 0 | 15,992 |
| `kx_builder` | 10 | 10 | 0 | 8,468 |
| `kx_shared` | 7 | 7 | 0 | 2,928 |
| `kx_cli` | 7 | 7 | 0 | 2,700 |
| `(root)` | 54 | 1 | 19 | 620 |
| `docs` | 38 | 0 | 38 | 0 |
| `profiles` | 6 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `policies` | 3 | 0 | 0 | 0 |
| `templates` | 3 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **6,530**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **29**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **567**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **893** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`, `tools/kristal-operations/retained-tools/Kristal/Kristal-Manager/pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/full-tests.yml`
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `tools/kristal-operations/retained-tools/Kristal/Kristal-Framework/schemas/v9/README.md`, `tools/kristal-operations/retained-tools/Kristal/Kristal-Framework/schemas/v9/kristal-activation.schema.json`, `tools/kristal-operations/retained-tools/Kristal/Kristal-Framework/schemas/v9/kristal-derivation.schema.json` (+27 more)
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **803** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **33** files
- Excluded `private-local`: **2** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **24**

## Measurement Notes

- Generated: `2026-12-18T02:09:16.375989+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
