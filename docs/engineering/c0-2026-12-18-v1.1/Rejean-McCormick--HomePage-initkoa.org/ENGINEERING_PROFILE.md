# Rejean-McCormick/HomePage-initkoa.org

- Profil genere : 2026-12-18T14:47:52.958470+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `339725053ff32e9432771bc90f4600b822915f4e3d6077eacb9d86dfe25843fc`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **800** files in the active engineering surface
- **277** active source files
- **277** production source files
- **0** test source files
- **453** active documentation files
- **34,186** production nonblank physical source lines
- **0** test nonblank physical source lines
- **2** migration-related files

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 249 | 249 | 33,814 | 0 |
| test | 0 | 0 | 0 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 1,413 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 451 | 450 | 648,303 | 1 |
| content | 61 | 61 | 28,780 | 0 |
| configuration | 4 | 2 | 99 | 0 |
| asset | 28 | 0 | 0 | 0 |
| other | 5 | 0 | 0 | 0 |
| excluded | 37 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **33,814** nonblank text lines
- Unique application + test candidates (within this project): **33,618** nonblank text lines
- Exact duplicate candidate lines removed: **196**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| TypeScript | 22,520 | 22,496 |
| JavaScript | 8,029 | 7,857 |
| Python | 1,852 | 1,852 |
| CSS | 1,131 | 1,131 |
| SQL | 281 | 281 |
| HTML | 1 | 1 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 22,520 |
| JavaScript | 8,029 |
| HTML | 2,089 |
| CSS | 1,131 |
| SQL | 281 |
| Python | 136 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `app` | 360 | 170 | 187 | 20,146 |
| `scripts` | 21 | 21 | 0 | 5,499 |
| `lib` | 26 | 24 | 0 | 2,890 |
| `components` | 21 | 21 | 0 | 2,562 |
| `content` | 34 | 29 | 1 | 2,088 |
| `(root)` | 34 | 8 | 18 | 557 |
| `supabase` | 2 | 2 | 0 | 281 |
| `styles` | 1 | 1 | 0 | 162 |
| `public` | 263 | 1 | 218 | 1 |
| `docs` | 14 | 0 | 14 | 0 |
| `initkoa-delivery-test` | 14 | 0 | 12 | 0 |
| `_diagnostics` | 4 | 0 | 3 | 0 |
| `data` | 4 | 0 | 0 | 0 |
| `tools` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,334**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **16**
- Maximum CCN: **316**
- Functions with CCN > 15: **71**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Linting** — configured/detected via `.eslintrc.json`
- **Static typing** — configured/detected via `tsconfig.json`

## Analysis Scope

- Active surface: **800** files
- Excluded `archive-copy`: **28** files
- Excluded `dependency-lock`: **1** files
- Excluded `generated-file`: **1** files
- Excluded `local-ignore`: **5** files
- Excluded `private-local`: **2** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:47:50.891726+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
