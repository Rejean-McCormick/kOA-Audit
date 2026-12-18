# Rejean-McCormick/Kompiler

- Profil genere : 2026-12-18T02:08:26.200595+00:00
- SHA-256 du rapport original : `0bb73ddb33006a77139f89f0f6744cb4616a7d53b1c25f9b12cfe220634c1c24`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **234** files in the active engineering surface
- **110** active source files
- **75** production source files
- **35** test source files
- **80** active documentation files
- **6,512** production nonblank physical source lines
- **1,905** test nonblank physical source lines
- **7** schema-related files
- **9** probable HTTP route declarations *(medium-confidence framework scan)*
- **100** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,376 |
| TypeScript | 33 |
| Rust | 6 |
| HTML | 1 |
| CSS | 1 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 64 | 63 | 0 | 6,227 |
| `tests` | 37 | 35 | 1 | 1,905 |
| `scripts` | 6 | 6 | 0 | 244 |
| `desktop` | 11 | 6 | 0 | 41 |
| `docs` | 68 | 0 | 68 | 0 |
| `(root)` | 22 | 0 | 10 | 0 |
| `adapters` | 14 | 0 | 0 | 0 |
| `examples` | 5 | 0 | 0 | 0 |
| `schemas` | 4 | 0 | 0 | 0 |
| `.github` | 2 | 0 | 1 | 0 |
| `config` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **569**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **41.8**
- Maximum CCN: **270**
- Functions with CCN > 15: **67**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **100** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/ADR/0001-local-first.md`, `docs/ADR/0002-declarative-query-plans.md`, `docs/ADR/0003-kristal-v6-semantics.md` (+4 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `schemas/kompiler-capabilities.schema.json`, `schemas/kompiler-context-pack.schema.json`, `schemas/kompiler-error.schema.json` (+1 more)
- **Static typing** — configured/detected via `desktop/tsconfig.json`, `pyproject.toml`

## Analysis Scope

- Active surface: **234** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **16**

## Measurement Notes

- Generated: `2026-12-18T02:08:25.988262+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
