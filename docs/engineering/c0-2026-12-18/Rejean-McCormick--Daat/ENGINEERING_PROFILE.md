# Rejean-McCormick/Daat

- Profil genere : 2026-12-18T02:04:43.923094+00:00
- SHA-256 du rapport original : `629dc22e894d89175a4bcb361bca725d2210175ac1ae9c345de4ab13d9db6780`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **280** files in the active engineering surface
- **80** active source files
- **57** production source files
- **23** test source files
- **147** active documentation files
- **5,605** production nonblank physical source lines
- **1,933** test nonblank physical source lines
- **24** schema-related files
- **224** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 7,529 |
| Shell | 9 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 71 | 50 | 5 | 5,375 |
| `tests` | 23 | 23 | 0 | 1,933 |
| `tools` | 5 | 4 | 0 | 110 |
| `docs` | 91 | 1 | 91 | 62 |
| `examples` | 7 | 1 | 1 | 49 |
| `(root)` | 25 | 1 | 16 | 9 |
| `wiki` | 34 | 0 | 34 | 0 |
| `contracts` | 13 | 0 | 0 | 0 |
| `mappings` | 10 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **624**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **35.7**
- Maximum CCN: **157**
- Functions with CCN > 15: **92**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **224** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-0001-DAAT-PURPOSE.md`, `docs/decisions/ADR-0002-ALIGNMENT-MEASUREMENT.md`, `docs/decisions/ADR-0003-IK-PROFILE-GOVERNANCE.md` (+2 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/test.yml`
- **Machine-readable schemas** — configured/detected via `docs/pont-information/schemas/context-bundle.example.schema.json`, `docs/pont-information/schemas/source-job.local.schema.json`

## Analysis Scope

- Active surface: **280** files
- Excluded `local-ignore`: **4** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T02:04:43.800696+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
