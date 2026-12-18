# Rejean-McCormick/UCKK

- Profil genere : 2026-12-18T14:47:33.503947+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `7b55797c155a024a04a858a436be754f745a6e2b391f909aedfd689f704d245e`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,099** files in the active engineering surface
- **787** active source files
- **737** production source files
- **50** test source files
- **91** active documentation files
- **303,486** production nonblank physical source lines
- **23,026** test nonblank physical source lines
- **4** schema-related files

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 637 | 637 | 263,331 | 0 |
| test | 49 | 49 | 22,308 | 0 |
| review | 179 | 179 | 55,987 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 12 | 12 | 5,061 | 0 |
| documentation | 86 | 85 | 54,767 | 1 |
| content | 89 | 89 | 125,716 | 0 |
| configuration | 9 | 8 | 2,445 | 0 |
| asset | 19 | 0 | 0 | 0 |
| other | 19 | 0 | 0 | 0 |
| excluded | 62 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **285,639** nonblank text lines
- Unique application + test candidates (within this project): **284,314** nonblank text lines
- Exact duplicate candidate lines removed: **1,325**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| PHP | 242,267 | 242,267 |
| JavaScript | 20,141 | 20,141 |
| SCSS | 8,568 | 8,568 |
| CSS | 6,674 | 6,674 |
| PowerShell | 3,789 | 2,464 |
| Python | 3,562 | 3,562 |
| Shell | 602 | 602 |
| Batch | 36 | 36 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| PHP | 283,171 |
| JavaScript | 20,141 |
| SCSS | 8,568 |
| CSS | 6,674 |
| PowerShell | 3,789 |
| Python | 3,562 |
| Shell | 602 |
| HTML | 5 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `mod` | 394 | 323 | 31 | 163,057 |
| `local` | 322 | 230 | 1 | 88,564 |
| `admin` | 91 | 79 | 0 | 30,531 |
| `theme` | 65 | 43 | 0 | 14,654 |
| `course` | 28 | 22 | 0 | 8,839 |
| `tools` | 22 | 17 | 1 | 7,748 |
| `ai` | 20 | 19 | 0 | 4,488 |
| `blocks` | 24 | 19 | 0 | 4,163 |
| `report` | 30 | 26 | 0 | 3,406 |
| `uckk-tools` | 7 | 7 | 0 | 602 |
| `(root)` | 5 | 1 | 3 | 455 |
| `docs` | 54 | 1 | 54 | 5 |
| `academic_registry_json` | 14 | 0 | 0 | 0 |
| `uckk-presets` | 13 | 0 | 0 | 0 |
| `data` | 7 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **11,695**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **16**
- Maximum CCN: **344**
- Functions with CCN > 15: **596**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/static-sanity.yml`

## Analysis Scope

- Active surface: **1,099** files
- Excluded `diagnostic-evidence`: **44** files
- Excluded `local-ignore`: **9** files
- Excluded `snapshot-noise`: **9** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T14:47:33.177681+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
