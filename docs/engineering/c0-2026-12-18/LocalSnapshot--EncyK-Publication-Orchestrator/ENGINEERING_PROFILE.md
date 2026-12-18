# LocalSnapshot/EncyK-Publication-Orchestrator

- Profil genere : 2026-12-18T02:05:22.188866+00:00
- SHA-256 du rapport original : `2b10398d7dd3d9f431aeb8468efdae61ca85b1fc729e542bf52faed13a7f1aad`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **81** files in the active engineering surface
- **27** active source files
- **16** production source files
- **11** test source files
- **46** active documentation files
- **1,539** production nonblank physical source lines
- **489** test nonblank physical source lines
- **40** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,952 |
| PowerShell | 76 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 12 | 12 | 0 | 1,323 |
| `tests` | 11 | 11 | 0 | 489 |
| `scripts` | 4 | 4 | 0 | 216 |
| `docs` | 41 | 0 | 41 | 0 |
| `(root)` | 10 | 0 | 4 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |
| `examples` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **149**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **36.8**
- Maximum CCN: **140**
- Functions with CCN > 15: **17**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **40** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/ADR/0001_COORDINATION_LOCALE.md`, `docs/ADR/0002_PUBLICATION_FAIL_CLOSED.md`, `docs/ADR/0003_DEUX_LECTEURS.md`
- **CI configuration** — configured/detected via `.github/workflows/test.yml`

## Analysis Scope

- Active surface: **81** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:05:22.162220+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
