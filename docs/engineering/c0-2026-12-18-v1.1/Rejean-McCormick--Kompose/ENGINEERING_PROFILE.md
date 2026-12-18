# Rejean-McCormick/Kompose

- Profil genere : 2026-12-18T14:42:04.381783+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `a4ed96f1b7f65fb3223e8eb47e10d63be4fe68d283675208e55cc63424649a42`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **164** files in the active engineering surface
- **38** active source files
- **26** production source files
- **12** test source files
- **65** active documentation files
- **2,201** production nonblank physical source lines
- **946** test nonblank physical source lines
- **16** schema-related files
- **131** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 40 | 40 | 2,889 | 0 |
| test | 12 | 12 | 946 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 281 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 61 | 61 | 1,738 | 0 |
| content | 26 | 26 | 2,015 | 0 |
| configuration | 21 | 18 | 1,585 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 1 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,835** nonblank text lines
- Unique application + test candidates (within this project): **3,508** nonblank text lines
- Exact duplicate candidate lines removed: **327**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,707 | 3,380 |
| Batch | 128 | 128 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,147 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 31 | 15 | 10 | 1,384 |
| `src` | 15 | 15 | 0 | 1,087 |
| `tests` | 8 | 8 | 0 | 676 |
| `docs` | 41 | 0 | 41 | 0 |
| `(root)` | 28 | 0 | 10 | 0 |
| `examples` | 22 | 0 | 2 | 0 |
| `contracts` | 18 | 0 | 2 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **245**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **32.8**
- Maximum CCN: **95**
- Functions with CCN > 15: **40**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **131** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/0001-navigateur-sans-usb.md`, `docs/adr/0002-kristal-savoir-distinct-du-gardien.md`, `docs/adr/0003-lecteur-deterministe-sans-ia.md` (+8 more)
- **CI configuration** — configured/detected via `.github/workflows/check.yml`
- **Machine-readable schemas** — configured/detected via `contracts/schemas/access-grant.schema.json`, `contracts/schemas/capsule.schema.json`, `contracts/schemas/diagnostic-blueprint.schema.json` (+12 more)

## Analysis Scope

- Active surface: **164** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:42:04.253297+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
