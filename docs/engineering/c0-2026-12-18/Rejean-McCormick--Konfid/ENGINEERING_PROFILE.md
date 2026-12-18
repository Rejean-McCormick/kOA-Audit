# Rejean-McCormick/Konfid

- Profil genere : 2026-12-18T02:08:29.093013+00:00
- SHA-256 du rapport original : `686c3a6f551cfdab5db89d4e403057ee3a43e5f74a30f88c767a048b7c7ecb57`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **122** files in the active engineering surface
- **52** active source files
- **39** production source files
- **13** test source files
- **32** active documentation files
- **5,304** production nonblank physical source lines
- **1,150** test nonblank physical source lines
- **5** migration-related files
- **2** schema-related files
- **49** probable HTTP route declarations *(medium-confidence framework scan)*
- **62** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 6,444 |
| Shell | 10 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 38 | 32 | 5 | 4,200 |
| `tests` | 12 | 12 | 0 | 1,085 |
| `migrations` | 5 | 4 | 0 | 605 |
| `tools` | 7 | 3 | 3 | 554 |
| `scripts` | 1 | 1 | 0 | 10 |
| `(root)` | 23 | 0 | 7 | 0 |
| `docs` | 15 | 0 | 15 | 0 |
| `deploy` | 10 | 0 | 0 | 0 |
| `examples` | 5 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `integrations` | 2 | 0 | 1 | 0 |
| `constraints` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **336**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **26**
- Maximum CCN: **96**
- Functions with CCN > 15: **34**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **62** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/codeql.yml`
- **Containerization** — configured/detected via `Dockerfile`, `docker-compose.yml`

## Analysis Scope

- Active surface: **122** files
- Excluded `local-ignore`: **3** files
- Excluded `private-local`: **3** files
- Excluded `snapshot-noise`: **8** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T02:08:28.851608+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
