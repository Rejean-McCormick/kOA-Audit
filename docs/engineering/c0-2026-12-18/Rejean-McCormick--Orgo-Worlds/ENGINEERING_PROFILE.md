# Rejean-McCormick/Orgo-Worlds

- Profil genere : 2026-12-18T02:11:46.701605+00:00
- SHA-256 du rapport original : `1272937a1e65eab2390c910a9165831f423ec225415fc69002f7c785d98ecfa9`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **316** files in the active engineering surface
- **54** active source files
- **40** production source files
- **14** test source files
- **69** active documentation files
- **3,720** production nonblank physical source lines
- **479** test nonblank physical source lines
- **10** probable HTTP route declarations *(medium-confidence framework scan)*
- **7** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 1,593 |
| Python | 1,401 |
| JavaScript | 1,151 |
| PowerShell | 54 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 33 | 21 | 5 | 1,746 |
| `apps` | 13 | 11 | 0 | 1,174 |
| `world-packs` | 150 | 1 | 21 | 566 |
| `scripts` | 15 | 13 | 0 | 560 |
| `.koali-update-backups` | 3 | 1 | 0 | 78 |
| `(root)` | 42 | 2 | 8 | 42 |
| `packages` | 16 | 5 | 2 | 33 |
| `docs` | 32 | 0 | 32 | 0 |
| `fakeplant` | 9 | 0 | 1 | 0 |
| `runtime` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **382**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **19.95**
- Maximum CCN: **217**
- Functions with CCN > 15: **29**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **7** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Static typing** — configured/detected via `apps/api/tsconfig.json`, `apps/web/tsconfig.json`, `packages/ui/tsconfig.json`

## Analysis Scope

- Active surface: **316** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **8** files
- Excluded `private-local`: **6** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:11:45.811219+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
