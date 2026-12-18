# Rejean-McCormick/SemantiK_Runtime_Orchestrator

- Profil genere : 2026-12-18T02:11:54.424470+00:00
- SHA-256 du rapport original : `86fb22a70fb4a4c9134e0ceaa387cb43eaf840317c70b1a4309e909d0fa54cc8`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **90** files in the active engineering surface
- **42** active source files
- **24** production source files
- **18** test source files
- **31** active documentation files
- **1,807** production nonblank physical source lines
- **496** test nonblank physical source lines
- **5** schema-related files
- **49** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,303 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 23 | 17 | 5 | 1,471 |
| `tests` | 18 | 18 | 0 | 496 |
| `tools` | 4 | 4 | 0 | 224 |
| `integrations` | 9 | 3 | 2 | 112 |
| `(root)` | 15 | 0 | 9 | 0 |
| `docs` | 15 | 0 | 15 | 0 |
| `examples` | 3 | 0 | 0 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `interop` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **166**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **27.5**
- Maximum CCN: **77**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **49** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `schemas/orchestrator-config.schema.json`, `schemas/transaction-report.schema.json`

## Analysis Scope

- Active surface: **90** files
- Excluded `local-ignore`: **216** files
- Excluded `snapshot-noise`: **2** files
- Pruned dependency/cache/generated directories: **7**

## Measurement Notes

- Generated: `2026-12-18T02:11:54.214752+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
