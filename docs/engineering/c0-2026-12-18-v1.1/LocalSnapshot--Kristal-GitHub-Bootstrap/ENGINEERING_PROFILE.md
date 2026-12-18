# LocalSnapshot/Kristal-GitHub-Bootstrap

- Profil genere : 2026-12-18T14:43:38.671493+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `2d59dd8b5ea66cd6a62ffc3adb3ae8a552b42356884c60cfd30710c5bb1a26c2`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **40** files in the active engineering surface
- **14** active source files
- **9** production source files
- **5** test source files
- **17** active documentation files
- **3,937** production nonblank physical source lines
- **782** test nonblank physical source lines
- **68** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 12 | 12 | 4,516 | 0 |
| test | 5 | 5 | 782 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 26 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 16 | 16 | 498 | 0 |
| content | 0 | 0 | 0 | 0 |
| configuration | 4 | 3 | 78 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **5,298** nonblank text lines
- Unique application + test candidates (within this project): **5,298** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 5,282 | 5,282 |
| Batch | 16 | 16 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 4,719 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristal_github_bootstrap` | 8 | 8 | 0 | 3,826 |
| `tests` | 5 | 5 | 0 | 782 |
| `tools` | 1 | 1 | 0 | 111 |
| `(root)` | 16 | 0 | 9 | 0 |
| `docs` | 8 | 0 | 8 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `examples` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **299**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **26**
- Maximum CCN: **355**
- Functions with CCN > 15: **27**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **68** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`

## Analysis Scope

- Active surface: **40** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:43:38.628325+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
