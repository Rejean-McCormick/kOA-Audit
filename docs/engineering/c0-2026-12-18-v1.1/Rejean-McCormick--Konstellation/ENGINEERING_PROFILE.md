# Rejean-McCormick/Konstellation

- Profil genere : 2026-12-18T14:43:25.116109+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `07c1239a90ce1be663088604085ddcc9e8b29f38c0b5c0c04963bbc60e5d6e76`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **512** files in the active engineering surface
- **228** active source files
- **158** production source files
- **70** test source files
- **181** active documentation files
- **26,021** production nonblank physical source lines
- **5,252** test nonblank physical source lines
- **22** schema-related files
- **45** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 159 | 159 | 26,113 | 0 |
| test | 71 | 71 | 5,352 | 0 |
| review | 1 | 1 | 111 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 288 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 151 | 151 | 5,738 | 0 |
| content | 89 | 86 | 154,407 | 2 |
| configuration | 36 | 33 | 9,803 | 0 |
| asset | 2 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 187 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **31,465** nonblank text lines
- Unique application + test candidates (within this project): **31,368** nonblank text lines
- Exact duplicate candidate lines removed: **97**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 20,470 | 20,373 |
| Svelte | 4,211 | 4,211 |
| CSS | 3,400 | 3,400 |
| Python | 3,005 | 3,005 |
| Batch | 303 | 303 |
| HTML | 51 | 51 |
| PowerShell | 25 | 25 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 20,470 |
| Svelte | 4,211 |
| CSS | 3,400 |
| Python | 3,116 |
| HTML | 51 |
| PowerShell | 25 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 58 | 56 | 0 | 12,374 |
| `server` | 46 | 46 | 0 | 7,376 |
| `tests` | 70 | 70 | 0 | 5,252 |
| `scripts` | 32 | 32 | 0 | 2,859 |
| `tools` | 17 | 12 | 4 | 2,002 |
| `public` | 8 | 7 | 0 | 1,219 |
| `docs` | 163 | 1 | 163 | 111 |
| `(root)` | 28 | 4 | 12 | 80 |
| `examples` | 46 | 0 | 1 | 0 |
| `contracts` | 18 | 0 | 1 | 0 |
| `lenses-enriched` | 10 | 0 | 0 | 0 |
| `config` | 6 | 0 | 0 | 0 |
| `data` | 6 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `benchmarks` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,893**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **23**
- Maximum CCN: **1,360**
- Functions with CCN > 15: **221**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **45** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/ADR-0005-bounded-selection-tree.md`, `docs/adr/ADR-0006-kristal-v6-authority.md`, `docs/adr/ADR-0007-navigation-affordances.md` (+4 more)
- **Browser/E2E testing** — configured/detected via `CHANGELOG-PLAYWRIGHT-FIX.md`, `README-PLAYWRIGHT-FIX.md`, `docs/13-playwright.md` (+2 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/release.yml`
- **Machine-readable schemas** — configured/detected via `docs/koreograph/schemas/bundle.schema.json`, `docs/koreograph/schemas/presentation-plan.schema.json`, `docs/koreograph/schemas/production-request.schema.json` (+2 more)

## Analysis Scope

- Active surface: **512** files
- Excluded `archive-copy`: **4** files
- Excluded `dependency-lock`: **1** files
- Excluded `diagnostic-evidence`: **176** files
- Excluded `local-ignore`: **4** files
- Excluded `snapshot-noise`: **2** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T14:43:24.029139+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
