# Rejean-McCormick/Koali-Spaces

- Profil genere : 2026-12-18T02:08:17.190414+00:00
- SHA-256 du rapport original : `64ec081eb365b44d32c200332a61efd6428a9cc8cbe2fd2a7b268120481c7759`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **393** files in the active engineering surface
- **143** active source files
- **117** production source files
- **26** test source files
- **198** active documentation files
- **8,360** production nonblank physical source lines
- **1,896** test nonblank physical source lines
- **16** schema-related files
- **71** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 4,619 |
| JavaScript | 3,728 |
| Python | 1,012 |
| CSS | 544 |
| PowerShell | 353 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 76 | 75 | 0 | 4,547 |
| `server` | 17 | 17 | 0 | 1,717 |
| `tests-runtime` | 12 | 12 | 0 | 999 |
| `launcher` | 4 | 3 | 0 | 853 |
| `scripts` | 14 | 14 | 0 | 801 |
| `tests` | 12 | 12 | 0 | 593 |
| `.tandem_tour8` | 4 | 3 | 0 | 330 |
| `docs` | 191 | 2 | 191 | 186 |
| `tools` | 1 | 1 | 0 | 139 |
| `(root)` | 30 | 4 | 7 | 91 |
| `contracts` | 13 | 0 | 0 | 0 |
| `public` | 12 | 0 | 0 | 0 |
| `interface` | 4 | 0 | 0 | 0 |
| `config` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,130**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **16**
- Maximum CCN: **245**
- Functions with CCN > 15: **59**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **71** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/06-surface-layer/adr/0000-template.md`, `docs/06-surface-layer/adr/0001-common-oidc-sso-profile.md`, `docs/06-surface-layer/adr/README.md` (+4 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Linting** — configured/detected via `eslint.config.mjs`
- **Machine-readable schemas** — configured/detected via `docs/06-surface-layer/schemas/application-conformance-profile.schema.json`, `docs/06-surface-layer/schemas/runtime-registration.schema.json`, `docs/06-surface-layer/schemas/surface-descriptor-public.schema.json` (+1 more)
- **Static typing** — configured/detected via `tsconfig.json`

## Analysis Scope

- Active surface: **393** files
- Excluded `archive-copy`: **3** files
- Excluded `dependency-lock`: **1** files
- Excluded `diagnostic-evidence`: **118** files
- Excluded `generated-file`: **1** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **146** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T02:08:09.528675+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
