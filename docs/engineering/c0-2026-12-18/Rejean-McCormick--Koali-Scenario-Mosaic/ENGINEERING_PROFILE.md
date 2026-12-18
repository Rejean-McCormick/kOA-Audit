# Rejean-McCormick/Koali-Scenario-Mosaic

- Profil genere : 2026-12-18T02:08:23.255711+00:00
- SHA-256 du rapport original : `7ccc7374e6eead42b1731feb5287b761307b7b2dca12a21bd6d11175f603715f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **1,704** files in the active engineering surface
- **265** active source files
- **265** production source files
- **0** test source files
- **393** active documentation files
- **62,504** production nonblank physical source lines
- **0** test nonblank physical source lines
- **2** probable HTTP route declarations *(medium-confidence framework scan)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 55,971 |
| CSS | 3,652 |
| JavaScript | 1,351 |
| TypeScript | 1,105 |
| PowerShell | 294 |
| HTML | 131 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `integration` | 1,243 | 108 | 242 | 55,727 |
| `src` | 128 | 22 | 73 | 2,867 |
| `preview` | 117 | 108 | 0 | 1,946 |
| `scripts` | 22 | 22 | 0 | 1,848 |
| `.koali-update-backups` | 4 | 2 | 0 | 77 |
| `(root)` | 17 | 3 | 7 | 39 |
| `public` | 101 | 0 | 0 | 0 |
| `docs` | 71 | 0 | 71 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **926**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **30.75**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **105**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Static typing** — configured/detected via `tsconfig.json`

## Analysis Scope

- Active surface: **1,704** files
- Excluded `archive-copy`: **6** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **13** files
- Excluded `private-local`: **54** files
- Pruned dependency/cache/generated directories: **24**

## Measurement Notes

- Generated: `2026-12-18T02:08:22.166066+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
