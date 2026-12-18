# Rejean-McCormick/EncyKlopedia

- Profil genere : 2026-11-23T13:40:51.179626+00:00
- SHA-256 du rapport original : `9ed96310d414029102a829a171b15699eea7e94a67e701ebdf1bf48bc80706f5`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **5,324** files in the active engineering surface
- **844** active source files
- **684** production source files
- **160** test source files
- **2,004** active documentation files
- **509,594** production nonblank physical source lines
- **30,659** test nonblank physical source lines
- **41** schema-related files
- **988** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 408,122 |
| PHP | 103,954 |
| PowerShell | 13,240 |
| JavaScript | 9,011 |
| HTML | 2,759 |
| CSS | 1,839 |
| SQL | 1,119 |
| Shell | 209 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `ecosystem` | 4,801 | 677 | 1,809 | 511,209 |
| `tools` | 144 | 54 | 8 | 14,722 |
| `tests` | 53 | 53 | 0 | 5,327 |
| `_SAUVEGARDES_PROFONDEUR_KRISTAL` | 3 | 2 | 0 | 2,042 |
| `encyk_v32` | 10 | 10 | 0 | 1,798 |
| `OVERLAY_CONTEXTE_UNESCO_V28` | 3 | 3 | 0 | 1,382 |
| `(root)` | 114 | 31 | 16 | 1,244 |
| `_SAUVEGARDES_CODE_CONTEXTE_V28` | 1 | 1 | 0 | 953 |
| `outils_v30` | 6 | 4 | 0 | 626 |
| `tests_v32` | 2 | 2 | 0 | 395 |
| `src` | 4 | 4 | 0 | 363 |
| `public` | 3 | 3 | 0 | 192 |
| `docs` | 170 | 0 | 170 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `.github` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **8,929**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **26**
- Maximum CCN: **1,038**
- Functions with CCN > 15: **802**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **988** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `ecosystem/mediatheque/pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/v32-python.yml`
- **Linting** — configured/detected via `ecosystem/mediatheque/pyproject.toml`
- **Machine-readable schemas** — configured/detected via `ecosystem/Kristal_UNESCO_Factory/vendor/kit/schemas/README.md`, `ecosystem/Kristal_UNESCO_Factory/vendor/kit/schemas/ai-coverage.schema.json`, `ecosystem/Kristal_UNESCO_Factory/vendor/kit/schemas/ai-index.schema.json` (+26 more)
- **Static typing** — configured/detected via `ecosystem/mediatheque/pyproject.toml`

## Analysis Scope

- Active surface: **5,324** files
- Excluded `archive-copy`: **36** files
- Excluded `local-ignore`: **7** files
- Excluded `private-local`: **2** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-11-23T13:40:50.600936+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
