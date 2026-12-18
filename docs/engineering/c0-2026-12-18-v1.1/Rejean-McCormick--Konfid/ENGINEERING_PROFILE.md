# Rejean-McCormick/Konfid

- Profil genere : 2026-12-18T14:42:06.582562+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `817d9e52de95454e8b49cb9aa7d15d95acf102b17957ff34cc6ad0a3f9c57cce`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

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

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 43 | 43 | 5,364 | 0 |
| test | 13 | 13 | 1,150 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 230 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 30 | 30 | 1,176 | 0 |
| content | 19 | 19 | 4,970 | 0 |
| configuration | 11 | 6 | 259 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 4 | 0 | 0 | 0 |
| excluded | 14 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **6,514** nonblank text lines
- Unique application + test candidates (within this project): **6,171** nonblank text lines
- Exact duplicate candidate lines removed: **343**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 6,444 | 6,101 |
| Batch | 60 | 60 |
| Shell | 10 | 10 |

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

- Generated: `2026-12-18T14:42:06.291548+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
