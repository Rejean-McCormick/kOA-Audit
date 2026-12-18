# Rejean-McCormick/Koali-Scenario-Mosaic

- Profil genere : 2026-12-18T14:41:56.231446+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b0ee79fb352edda06c5d60dc4b3fea06d86ef4634d026b0d3d82e19766af211f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,704** files in the active engineering surface
- **265** active source files
- **265** production source files
- **0** test source files
- **393** active documentation files
- **62,504** production nonblank physical source lines
- **0** test nonblank physical source lines
- **2** probable HTTP route declarations *(medium-confidence framework scan)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 246 | 246 | 62,255 | 0 |
| test | 0 | 0 | 0 | 0 |
| review | 2 | 2 | 159 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 108 | 108 | 26,826 | 0 |
| archive | 81 | 77 | 5,583 | 0 |
| documentation | 316 | 316 | 6,878 | 0 |
| content | 714 | 714 | 129,328 | 0 |
| configuration | 31 | 7 | 72 | 0 |
| asset | 111 | 0 | 0 | 0 |
| other | 95 | 0 | 0 | 0 |
| excluded | 74 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **62,255** nonblank text lines
- Unique application + test candidates (within this project): **14,891** nonblank text lines
- Exact duplicate candidate lines removed: **47,364**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 55,950 | 8,586 |
| CSS | 3,652 | 3,652 |
| JavaScript | 1,351 | 1,351 |
| TypeScript | 890 | 890 |
| PowerShell | 294 | 294 |
| HTML | 115 | 115 |
| Batch | 3 | 3 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 55,971 |
| CSS | 3,652 |
| JavaScript | 1,351 |
| TypeScript | 1,105 |
| PowerShell | 294 |
| HTML | 131 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `integration` | 1,243 | 108 | 242 | 55,727 |
| `src` | 128 | 22 | 73 | 2,867 |
| `preview` | 117 | 108 | 0 | 1,946 |
| `scripts` | 22 | 22 | 0 | 1,848 |
| `.koali-update-backups` | 4 | 2 | 0 | 77 |
| `(root)` | 17 | 3 | 7 | 39 |
| `public` | 101 | 0 | 0 | 0 |
| `docs` | 71 | 0 | 71 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **926**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **30.75**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **105**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Static typing** — configured/detected via `tsconfig.json`

## Analysis Scope

- Active surface: **1,704** files
- Excluded `archive-copy`: **6** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **13** files
- Excluded `private-local`: **54** files
- Pruned dependency/cache/generated directories: **24**

## Measurement Notes

- Generated: `2026-12-18T14:41:54.971467+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
