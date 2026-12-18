# Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit

- Profil genere : 2026-12-18T14:41:11.800301+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `f1fd206e35a817f1860b5b1abcfc0ea588b4bf8f50e30c345085abcfca9b0d55`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **6,472** files in the active engineering surface
- **3,101** active source files
- **3,055** production source files
- **46** test source files
- **6,297** active documentation files
- **278,485** production nonblank physical source lines
- **3,279** test nonblank physical source lines
- **23** schema-related files
- **232** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 66 | 66 | 12,731 | 0 |
| test | 45 | 45 | 3,260 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 6,063 | 6,063 | 568,547 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 199 | 199 | 7,021 | 0 |
| content | 62 | 62 | 30,411 | 0 |
| configuration | 13 | 11 | 539 | 0 |
| asset | 19 | 0 | 0 | 0 |
| other | 5 | 0 | 0 | 0 |
| excluded | 18 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **15,991** nonblank text lines
- Unique application + test candidates (within this project): **15,991** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 12,442 | 12,442 |
| JavaScript | 2,619 | 2,619 |
| CSS | 681 | 681 |
| HTML | 121 | 121 |
| PowerShell | 87 | 87 |
| Batch | 41 | 41 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| HTML | 267,955 |
| Python | 10,422 |
| JavaScript | 2,619 |
| CSS | 681 |
| PowerShell | 87 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `docs` | 6,145 | 3,011 | 6,145 | 271,076 |
| `koa_audit` | 40 | 38 | 0 | 6,960 |
| `tests` | 45 | 45 | 0 | 3,260 |
| `(root)` | 21 | 3 | 11 | 289 |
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

- Active surface: **6,472** files
- Excluded `diagnostic-evidence`: **7** files
- Excluded `local-ignore`: **10** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:41:11.241034+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
