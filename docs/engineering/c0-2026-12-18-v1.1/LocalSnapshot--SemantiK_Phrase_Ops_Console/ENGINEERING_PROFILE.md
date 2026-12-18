# LocalSnapshot/SemantiK_Phrase_Ops_Console

- Profil genere : 2026-12-18T14:47:04.401898+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `1032557e34393d5c0fef59dd65dcc5f7f6e665c3be5454cfbb4a850589ed635c`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,621** files in the active engineering surface
- **16** active source files
- **15** production source files
- **1** test source files
- **18** active documentation files
- **4,628** production nonblank physical source lines
- **42** test nonblank physical source lines
- **6** migration-related files
- **1** schema-related files
- **5** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 124 | 124 | 10,546 | 0 |
| test | 1 | 1 | 42 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 3,004 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 16 | 16 | 704 | 0 |
| content | 282 | 282 | 211,208 | 0 |
| configuration | 0 | 0 | 0 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1,196 | 0 | 0 | 0 |
| excluded | 23 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **10,588** nonblank text lines
- Unique application + test candidates (within this project): **9,900** nonblank text lines
- Exact duplicate candidate lines removed: **688**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 6,587 | 6,587 |
| Grammatical Framework | 3,880 | 3,192 |
| HTML | 100 | 100 |
| Batch | 21 | 21 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 4,570 |
| HTML | 100 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `bundle` | 108 | 13 | 4 | 4,528 |
| `state` | 1,495 | 2 | 2 | 100 |
| `tests` | 1 | 1 | 0 | 42 |
| `(root)` | 10 | 0 | 5 | 0 |
| `docs` | 7 | 0 | 7 | 0 |

## Complexity

- Functions analyzed by Lizard: **137**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **79.4**
- Maximum CCN: **449**
- Functions with CCN > 15: **24**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **5** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **1,621** files
- Excluded `diagnostic-evidence`: **23** files
- Pruned dependency/cache/generated directories: **59**

## Measurement Notes

- Generated: `2026-12-18T14:47:04.185926+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
