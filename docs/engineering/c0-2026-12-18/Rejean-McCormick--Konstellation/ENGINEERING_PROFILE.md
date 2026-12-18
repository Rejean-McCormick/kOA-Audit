# Rejean-McCormick/Konstellation

- Profil genere : 2026-12-18T02:09:29.634659+00:00
- SHA-256 du rapport original : `7cb7634e9d121d9b5680269bc91171e4709c03c33d5f05b9e3d9118fadbf29df`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **512** files in the active engineering surface
- **228** active source files
- **158** production source files
- **70** test source files
- **181** active documentation files
- **26,021** production nonblank physical source lines
- **5,252** test nonblank physical source lines
- **22** schema-related files
- **45** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 20,470 |
| Svelte | 4,211 |
| CSS | 3,400 |
| Python | 3,116 |
| HTML | 51 |
| PowerShell | 25 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 58 | 56 | 0 | 12,374 |
| `server` | 46 | 46 | 0 | 7,376 |
| `tests` | 70 | 70 | 0 | 5,252 |
| `scripts` | 32 | 32 | 0 | 2,859 |
| `tools` | 17 | 12 | 4 | 2,002 |
| `public` | 8 | 7 | 0 | 1,219 |
| `docs` | 163 | 1 | 163 | 111 |
| `(root)` | 28 | 4 | 12 | 80 |
| `examples` | 46 | 0 | 1 | 0 |
| `contracts` | 18 | 0 | 1 | 0 |
| `lenses-enriched` | 10 | 0 | 0 | 0 |
| `config` | 6 | 0 | 0 | 0 |
| `data` | 6 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `benchmarks` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,893**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **23**
- Maximum CCN: **1,360**
- Functions with CCN > 15: **221**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **45** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/ADR-0005-bounded-selection-tree.md`, `docs/adr/ADR-0006-kristal-v6-authority.md`, `docs/adr/ADR-0007-navigation-affordances.md` (+4 more)
- **Browser/E2E testing** — configured/detected via `CHANGELOG-PLAYWRIGHT-FIX.md`, `README-PLAYWRIGHT-FIX.md`, `docs/13-playwright.md` (+2 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/release.yml`
- **Machine-readable schemas** — configured/detected via `docs/koreograph/schemas/bundle.schema.json`, `docs/koreograph/schemas/presentation-plan.schema.json`, `docs/koreograph/schemas/production-request.schema.json` (+2 more)

## Analysis Scope

- Active surface: **512** files
- Excluded `archive-copy`: **4** files
- Excluded `dependency-lock`: **1** files
- Excluded `diagnostic-evidence`: **176** files
- Excluded `local-ignore`: **4** files
- Excluded `snapshot-noise`: **2** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T02:09:28.579857+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
