# Rejean-McCormick/SemantiK-Architect

- Profil genere : 2026-12-18T02:11:50.987306+00:00
- SHA-256 du rapport original : `301febb8d640b3417f7a9cc27878745742950efc98725d17d5dafeebb7c29c22`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **367** files in the active engineering surface
- **149** active source files
- **108** production source files
- **41** test source files
- **102** active documentation files
- **5,970** production nonblank physical source lines
- **1,615** test nonblank physical source lines
- **21** schema-related files
- **111** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 7,585 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 102 | 96 | 5 | 5,161 |
| `tests` | 41 | 41 | 0 | 1,615 |
| `tools` | 9 | 9 | 0 | 696 |
| `integrations` | 9 | 3 | 2 | 113 |
| `docs` | 78 | 0 | 78 | 0 |
| `profiles` | 58 | 0 | 7 | 0 |
| `runtime` | 30 | 0 | 2 | 0 |
| `schemas` | 16 | 0 | 0 | 0 |
| `(root)` | 13 | 0 | 6 | 0 |
| `examples` | 8 | 0 | 2 | 0 |
| `.github` | 2 | 0 | 0 | 0 |
| `interop` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **583**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **31**
- Maximum CCN: **140**
- Functions with CCN > 15: **71**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **111** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/ADR-0001-single-canonical-architecture.md`, `docs/adr/ADR-0002-articulation-not-content-selection.md`, `docs/adr/ADR-0003-typed-semantic-graph-and-obligations.md` (+13 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/capability_manifest.schema.json`, `schemas/capability_profile.schema.json`, `schemas/communication_request.schema.json` (+13 more)

## Analysis Scope

- Active surface: **367** files
- Excluded `diagnostic-evidence`: **422** files
- Excluded `local-ignore`: **93** files
- Excluded `private-local`: **1** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **41**

## Measurement Notes

- Generated: `2026-12-18T02:11:50.652122+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
