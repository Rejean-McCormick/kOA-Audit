# Rejean-McCormick/Koali-Spaces

- Profil genere : 2026-12-18T14:41:47.273648+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `d52971e9091ff82d8fa7f95b7de8e999d2863c93e5279e72abd8221d6b9684af`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **393** files in the active engineering surface
- **143** active source files
- **117** production source files
- **26** test source files
- **198** active documentation files
- **8,360** production nonblank physical source lines
- **1,896** test nonblank physical source lines
- **16** schema-related files
- **71** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 126 | 126 | 9,073 | 0 |
| test | 26 | 26 | 1,896 | 0 |
| review | 2 | 2 | 186 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 443 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 187 | 187 | 3,889 | 0 |
| content | 15 | 15 | 2,177 | 0 |
| configuration | 25 | 22 | 3,719 | 0 |
| asset | 9 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 271 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **10,969** nonblank text lines
- Unique application + test candidates (within this project): **10,798** nonblank text lines
- Exact duplicate candidate lines removed: **171**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| TypeScript | 4,619 | 4,619 |
| JavaScript | 3,542 | 3,371 |
| Python | 1,810 | 1,810 |
| CSS | 544 | 544 |
| PowerShell | 353 | 353 |
| Batch | 101 | 101 |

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

- Generated: `2026-12-18T14:41:38.008514+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
