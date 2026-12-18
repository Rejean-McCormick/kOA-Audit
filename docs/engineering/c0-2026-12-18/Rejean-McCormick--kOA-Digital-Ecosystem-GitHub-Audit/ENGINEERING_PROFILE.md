# Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit

- Profil genere : 2026-12-18T02:07:43.513619+00:00
- SHA-256 du rapport original : `ec53f3bef531aacb172d13053c8e4e719cf5bd45bf70ca9e9f09e8a969e1457e`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **6,375** files in the active engineering surface
- **3,100** active source files
- **3,054** production source files
- **46** test source files
- **6,199** active documentation files
- **278,484** production nonblank physical source lines
- **3,279** test nonblank physical source lines
- **23** schema-related files
- **232** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| HTML | 267,954 |
| Python | 10,422 |
| JavaScript | 2,619 |
| CSS | 681 |
| PowerShell | 87 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `docs` | 6,047 | 3,010 | 6,047 | 271,075 |
| `koa_audit` | 40 | 38 | 0 | 6,960 |
| `tests` | 45 | 45 | 0 | 3,260 |
| `(root)` | 22 | 3 | 11 | 289 |
| `private_evidence` | 48 | 3 | 0 | 121 |
| `scripts` | 1 | 1 | 0 | 58 |
| `profiles` | 137 | 0 | 121 | 0 |
| `wiki` | 20 | 0 | 20 | 0 |
| `.github` | 4 | 0 | 0 | 0 |
| `data` | 3 | 0 | 0 | 0 |
| `schemas` | 3 | 0 | 0 | 0 |
| `config` | 2 | 0 | 0 | 0 |
| `examples` | 2 | 0 | 0 | 0 |
| `patches` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,061**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **40**
- Maximum CCN: **504**
- Functions with CCN > 15: **114**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **232** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Browser/E2E testing** — configured/detected via `docs/publications/releases/20261212T203427Z-49023035973-1/gitbook/repos/Rejean-McCormick--Konstellation/7ceadeebb18fd53f5909-13-playwright.md.md`, `docs/publications/releases/20261212T203427Z-49023035973-1/gitbook/repos/Rejean-McCormick--Konstellation/c84ce9a447ffbe4ddbb4-README-PLAYWRIGHT-FIX.md.md`, `docs/publications/releases/20261212T203427Z-49023035973-1/repos/Rejean-McCormick--Konstellation/7ceadeebb18fd53f5909-13-playwright.md.html` (+1 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/dashboard-pages.yml`, `.github/workflows/observe.yml`
- **Machine-readable schemas** — configured/detected via `koa_audit/schemas/alignment-audit-candidate.v1.schema.json`, `schemas/legacy-record.schema.json`, `schemas/local-observation.schema.json` (+1 more)

## Analysis Scope

- Active surface: **6,375** files
- Excluded `diagnostic-evidence`: **7** files
- Excluded `local-ignore`: **10** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:07:43.167436+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
