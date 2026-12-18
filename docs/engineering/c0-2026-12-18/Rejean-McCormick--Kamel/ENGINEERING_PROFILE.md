# Rejean-McCormick/Kamel

- Profil genere : 2026-12-18T02:07:24.561642+00:00
- SHA-256 du rapport original : `ff1d7f10f877f5ae0f5831ac07ba8468bce85ec9c11b636afb55fcc940faa5bd`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **731** files in the active engineering surface
- **211** active source files
- **182** production source files
- **29** test source files
- **51** active documentation files
- **115,663** production nonblank physical source lines
- **8,445** test nonblank physical source lines
- **36** schema-related files
- **212** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 97,556 |
| Python | 9,159 |
| HTML | 9,050 |
| CSS | 8,343 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `scripts` | 115 | 115 | 0 | 88,982 |
| `tools` | 74 | 57 | 1 | 21,895 |
| `assets` | 109 | 18 | 0 | 10,437 |
| `templates` | 21 | 21 | 0 | 2,794 |
| `data` | 295 | 0 | 0 | 0 |
| `docs` | 46 | 0 | 46 | 0 |
| `schemas` | 34 | 0 | 0 | 0 |
| `config` | 19 | 0 | 0 | 0 |
| `(root)` | 18 | 0 | 4 | 0 |

## Complexity

- Functions analyzed by Lizard: **4,070**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **17**
- Maximum CCN: **651**
- Functions with CCN > 15: **219**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **212** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Browser/E2E testing** — configured/detected via `tools/diagnostics/playwright/kamel_playwright_demo.pyw`
- **Machine-readable schemas** — configured/detected via `schemas/academic-card.schema.json`, `schemas/assembly-request.schema.json`, `schemas/assembly-resolution.schema.json` (+27 more)

## Analysis Scope

- Active surface: **731** files
- Excluded `archive-copy`: **14** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **6,112** files
- Pruned dependency/cache/generated directories: **14**

## Measurement Notes

- Generated: `2026-12-18T02:07:24.020167+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
