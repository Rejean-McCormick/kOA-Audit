# Rejean-McCormick/BoKristal

- Profil genere : 2026-12-18T02:04:42.179824+00:00
- SHA-256 du rapport original : `e187ef24d1bd54dc934aa79ca6ea561c0c5b12af2fb73f759831ac9a49c1ee31`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **79** files in the active engineering surface
- **10** active source files
- **7** production source files
- **3** test source files
- **55** active documentation files
- **372** production nonblank physical source lines
- **87** test nonblank physical source lines
- **5** schema-related files
- **8** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 392 |
| HTML | 57 |
| Shell | 10 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `bokristal` | 6 | 6 | 0 | 362 |
| `tests` | 3 | 3 | 0 | 87 |
| `tools` | 1 | 1 | 0 | 10 |
| `docs` | 40 | 0 | 40 | 0 |
| `(root)` | 10 | 0 | 6 | 0 |
| `schemas` | 4 | 0 | 0 | 0 |
| `apps` | 3 | 0 | 3 | 0 |
| `deployment` | 2 | 0 | 0 | 0 |
| `examples` | 2 | 0 | 0 | 0 |
| `hardware` | 2 | 0 | 1 | 0 |
| `templates` | 2 | 0 | 2 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `infra` | 1 | 0 | 1 | 0 |
| `samples` | 1 | 0 | 1 | 0 |
| `sdk` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **33**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **25.6**
- Maximum CCN: **87**
- Functions with CCN > 15: **4**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **8** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/0001-product-not-standard.md`, `docs/adr/0002-offline-and-open.md`, `docs/adr/0003-hybrid-hardware.md` (+2 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `deployment/Dockerfile`
- **Machine-readable schemas** — configured/detected via `schemas/demo-editorial-input.schema.json`, `schemas/demo-manifest.schema.json`, `schemas/demo-query-response.schema.json` (+1 more)

## Analysis Scope

- Active surface: **79** files
- Excluded `local-ignore`: **4** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:04:42.121431+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
