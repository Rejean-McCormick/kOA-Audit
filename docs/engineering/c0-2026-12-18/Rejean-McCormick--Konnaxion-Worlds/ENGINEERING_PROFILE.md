# Rejean-McCormick/Konnaxion-Worlds

- Profil genere : 2026-12-18T02:09:23.209590+00:00
- SHA-256 du rapport original : `92cf2a208c846962c1dab57748acf6f63286caf67f249b0c11d6eb45e7477229`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **554** files in the active engineering surface
- **85** active source files
- **70** production source files
- **15** test source files
- **169** active documentation files
- **8,969** production nonblank physical source lines
- **1,150** test nonblank physical source lines
- **5** migration-related files
- **1** schema-related files
- **38** probable HTTP route declarations *(medium-confidence framework scan)*
- **69** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 9,956 |
| PowerShell | 163 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `backend` | 88 | 73 | 7 | 9,176 |
| `tools` | 8 | 6 | 1 | 579 |
| `scripts` | 3 | 3 | 0 | 201 |
| `(root)` | 22 | 3 | 6 | 163 |
| `legacy-world-packs` | 218 | 0 | 99 | 0 |
| `universes` | 163 | 0 | 12 | 0 |
| `docs` | 44 | 0 | 44 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `examples` | 3 | 0 | 0 | 0 |
| `.koali-update-backups` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **481**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **27**
- Maximum CCN: **202**
- Functions with CCN > 15: **52**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **69** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/postgres-integration.yml`

## Analysis Scope

- Active surface: **554** files
- Excluded `local-ignore`: **2** files
- Excluded `private-local`: **4** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **14**

## Measurement Notes

- Generated: `2026-12-18T02:09:19.202974+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
