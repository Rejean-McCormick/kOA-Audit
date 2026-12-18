# Rejean-McCormick/Interaction-Kernel

- Profil genere : 2026-12-18T02:07:11.517338+00:00
- SHA-256 du rapport original : `dff30cc24e6b43c4dd726351459c5741557fb722cf8c4a30a6856c2d2dbceb83`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **192** files in the active engineering surface
- **51** active source files
- **32** production source files
- **19** test source files
- **57** active documentation files
- **1,272** production nonblank physical source lines
- **625** test nonblank physical source lines
- **28** schema-related files
- **30** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,573 |
| TypeScript | 140 |
| JavaScript | 108 |
| PowerShell | 42 |
| Shell | 34 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `runtime` | 34 | 25 | 4 | 853 |
| `tools` | 16 | 10 | 4 | 485 |
| `adapters` | 11 | 6 | 4 | 309 |
| `scripts` | 9 | 9 | 0 | 227 |
| `tests` | 1 | 1 | 0 | 23 |
| `contracts` | 45 | 0 | 0 | 0 |
| `docs` | 32 | 0 | 32 | 0 |
| `locks` | 18 | 0 | 2 | 0 |
| `(root)` | 16 | 0 | 7 | 0 |
| `tck` | 6 | 0 | 3 | 0 |
| `.github` | 2 | 0 | 0 | 0 |
| `integrations` | 2 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **156**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **20.25**
- Maximum CCN: **55**
- Functions with CCN > 15: **12**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **30** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adrs/ADR-IK-01-runtime-pack-activation-owner.md`, `docs/adrs/ADR-IK-02-kristal-pin.md`, `docs/adrs/ADR-IK-03-decision-record.md` (+5 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `contracts/schemas/artifact-ref.schema.json`, `contracts/schemas/envelope.schema.json`, `contracts/schemas/export-manifest.schema.json` (+7 more)
- **Static typing** — configured/detected via `runtime/typescript/tsconfig.json`

## Analysis Scope

- Active surface: **192** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:07:11.384784+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
