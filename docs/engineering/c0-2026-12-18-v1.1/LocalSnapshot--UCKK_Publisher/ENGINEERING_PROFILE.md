# LocalSnapshot/UCKK_Publisher

- Profil genere : 2026-12-18T14:47:37.193608+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4d2c4bcd35373b197f9bfcaccb3fbc85a052652cf82cc85830aa6fe0dbfc2d3b`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **31** files in the active engineering surface
- **5** active source files
- **5** production source files
- **0** test source files
- **10** active documentation files
- **1,791** production nonblank physical source lines
- **0** test nonblank physical source lines

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 5 | 5 | 2,573 | 0 |
| test | 0 | 0 | 0 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 24 | 0 |
| archive | 4 | 4 | 1,972 | 0 |
| documentation | 9 | 9 | 291 | 0 |
| content | 3 | 3 | 95 | 0 |
| configuration | 5 | 4 | 217 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 4 | 0 | 0 | 0 |
| excluded | 53 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,573** nonblank text lines
- Unique application + test candidates (within this project): **2,573** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,532 | 2,532 |
| Shell | 26 | 26 |
| Batch | 15 | 15 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,740 |
| Shell | 26 |
| PHP | 25 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `(root)` | 13 | 1 | 4 | 885 |
| `backup_before_0.2.2_20261005-210504` | 4 | 2 | 0 | 867 |
| `server` | 4 | 1 | 1 | 26 |
| `templates` | 5 | 1 | 0 | 13 |
| `docs` | 5 | 0 | 5 | 0 |

## Complexity

- Functions analyzed by Lizard: **55**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **40.4**
- Maximum CCN: **199**
- Functions with CCN > 15: **6**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Containerization** — configured/detected via `backup_before_0.2.2_20261005-210504/Dockerfile.php`, `templates/Dockerfile.php`, `templates/docker-compose.yml`

## Analysis Scope

- Active surface: **31** files
- Excluded `diagnostic-evidence`: **14** files
- Excluded `local-ignore`: **39** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:47:37.144501+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
