# Rejean-McCormick/Kompose

- Profil genere : 2026-12-18T02:08:27.430458+00:00
- SHA-256 du rapport original : `1c8ce8d04e481561e0bb6c3b61f2de96334480e9dfffd6b0ed94c92c7167119f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **164** files in the active engineering surface
- **38** active source files
- **26** production source files
- **12** test source files
- **65** active documentation files
- **2,201** production nonblank physical source lines
- **946** test nonblank physical source lines
- **16** schema-related files
- **131** statically detected test declarations *(not executed-test count)*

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

- Generated: `2026-12-18T02:08:27.338344+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
