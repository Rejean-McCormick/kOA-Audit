<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](docs/MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](docs/CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<div align="center">
  <img src="docs/assets/logo.svg" alt="kOA Digital Ecosystem" width="90" />

  # kOA Digital Ecosystem — GitHub Audit

  **Evidence-based qualification, continuous improvement, engineering profiles, offline auditing, and a public-safe dashboard.**

  **Version 0.22.0 · Private ecosystem diagnostic bridge, evidence recognition and 47 functional spec sheets**
</div>


## Public dashboard / Tableau de bord public

**[Open the kOA Graph home dashboard / Ouvrir l’accueil de kOA Graph](https://rejean-mccormick.github.io/kOA-Graph/index.html#validations)** — official GitHub Pages entry point for the public application directory, graph and dated documentation. Public information is limited to published, evidence-scoped content; private local assessments and campaign records are not exposed.


## v0.22.0 — Private bridge with Diagnostic du kOA Digital Ecosystem

The audit can now **import a completed v5 LevelUpDiag ecosystem campaign** from `latest.zip`, `summary.json` or a campaign folder, with no tests or applications executed. Windows: **Outils avancés → Diagnostic écosystème**. CLI: `python -m koa_audit ecosystem-diag-import --input latest.zip` and `python -m koa_audit ecosystem-diag-status`. Imported, redacted observations are stored in the user's local application data; no raw paths, events, credentials or traces are added to the repository or GitHub Pages. Results **never change certification or security maturity**. [Integration guide](docs/ECOSYSTEM_DIAG_BRIDGE.md).

## kOA Graph — publication datée, sélectionnable / Dated selective publishing

The public GitHub Pages site is no longer redeployed on each `docs/` push. Open **Actions → kOA Graph - publication datee FR EN** and choose `selected` (e.g. `Kolor,Karacter`), `all`, or `rollback`. Start with `preview_only=true`; publishing requires `preview_only=false` and any configured `github-pages` environment approval. Documentation is archived with source commits and UTC dates, leaving earlier snapshots intact when development repositories change. See [FR/EN publishing guide](docs/PUBLICATIONS_DATEES_FR_EN.md).

## kOA Graph — published FR/EN interface / interface publique FR/EN

The GitHub Pages dashboard now offers a persistent **FR / EN** switch on the Command Center and Technical Observations pages. It links to each repository's README and wiki without copying the documents. Language selection changes UI labels only: raw evidence, system names, provenance, snapshots and engineering reports remain untouched and may be in their original language.

The repository already has a GitHub Pages deployment workflow (`.github/workflows/dashboard-pages.yml`). Publication instructions in both languages: [`docs/PUBLISH_FR_EN.md`](docs/PUBLISH_FR_EN.md). **The HTML/JS is public; private campaign records and local source files are never sent to Pages by this change.**

## v0.20.0 — Corrected source attribution and searchable file structure

The home dashboard now includes **Modules & fichiers** for all 47 supplied code snapshots. It is a reproducible, SHA-256-backed file-tree inventory, not a feature or security certification. The Skope and SenTient overclaims found in independent review were corrected and 16 descriptions backed only by test/docs files were downgraded. Existing JUnit results and dated campaign status remain intact. Read `docs/SOURCE_STRUCTURE_AND_LIMITS_2026_10_30.md` for scope and caveats.

## SmartDump: 35 additional source-grounded functional sheets — v0.20.0

The owner-provided `SmartDump_20261030_200705.zip` contains **35 new repository snapshots** and indexes, independently of 12 previously reviewed snapshots. The local dashboard now covers **47/49 official repositories with a representative functional spec sheet**, grounded in SHA-256 fingerprints of the corresponding archived source files. **Kompose and Kontexte were not in the bundle.** This is an evidence inventory, not a statement that every feature, control, or test suite has passed.

Important distinctions: **Konductor is design documentation rather than an implemented runtime in this ZIP**; **UCKK-Assets is a course/brand corpus, not a backend**; **kristal-public indicates BLOCKED hosted-collection qualification**; **Konstellation-Publisher is a local transaction rehearsal, not a remote deployer**. These states are preserved in their individual sheets. No new test execution, green checkmark, Git SHA attribution, security certification, or production verdict was fabricated for the 35 new snapshots. The **172 prior isolated test cases**, 10 scope-limited documentary qualifications, 53 security criteria and 33 architecture criteria remain unchanged. The source ZIPs themselves are **not redistributed**; the new private index stores selected source names and hashes only, and is frozen with new campaigns.

See [Snapshot batch review](docs/SMARTDUMP_35_REVIEW_2026_10_30.md) for the complete per-repository coverage and source caveats.

## Nine more source-grounded specification sheets — v0.18.0

This update reviews nine additional owner-provided ZIP snapshots: **Daat, EncyKlopedia, Interaction-Kernel, kOA-Linux-Koali, Koali-Spaces, Konfid, Konnaxion, Kristal-Framework and Orgo**. Together with the prior three, the local dashboard now contains **12 functional spec sheets** with **71 functional observations** and **59 technology/component entries**, all bound to individual ZIPs and hashed source members. A source observation does not constitute a successful test or an operational certification.

Three independently executed suites on extracted, isolated snapshots have reproducible local JUnit evidence: **Daat 99/99**, **EncyKlopedia 9/9**, and **Interaction-Kernel Python runtime 19/19** (with 14 additional subtests). Together with the two prior targeted suites (45 checks), this represents **172 passing test cases across five scoped runs**, not a generic readiness score or a total of security practices. Test logs are private/local, have SHA-256 checks, and are preserved in **new** dated campaigns. No provided ZIP is assumed equal to a current Git HEAD. The 53 security practices and historic qualification stage judgments are unchanged.

See [Nine-repository reviewed sources, execution scope and limitations](docs/SNAPSHOT_REVIEW_NINE_2026_10_30.md).

## Functional specification sheets — v0.17.0

The local landing page now opens on **Fonctionnalités** for each selected application: audience-facing tasks and components, with developer-facing **Technologies** grouped into frameworks, APIs/contracts, data, identity/access, security and tests. Every supported claim links to relative source paths and exact SHA-256 digests in the frozen snapshot review. We deliberately distinguish **code observed**, **scenario only**, **test definitions**, and **tests actually passed**. No existing security, production or full-feature maturity status is inferred.

Three user-supplied snapshots are reviewed: KonnaxionDiag, Konnaxion-Capsule-Manager and Konnaxion-Worlds (16 functional observations and 17 technology entries). Targeted unit tests were run on isolated copies of two ZIPs: **3/3 PASS for KonnaxionDiag** and **42/42 PASS for Capsule Manager Security Gate contracts**. Their sanitized JUnit reports are clickable only via the local dashboard. The 53 security pattern criteria stay separate and are **not** marked 42/53 passed. No repository HEAD is asserted to match these ZIPs. The remaining 2 official repos (Kompose and Kontexte) have no supplied functional source snapshot (see v0.20.0 above). New private campaigns keep frozen copies of this historical review and its test logs.

See [Functional specification sheets, test provenance and limitations](docs/FUNCTIONAL_SPECSHEETS_V017.md).

## Task-first navigation — v0.16.0

The Windows app uses **Pilotage / Dossiers des systèmes / Campagnes datées / Outils avancés**. The browser opens on **Validations**; applications (with optional Kristal map) and dated campaigns are separate spaces rather than an endlessly stacked dashboard. Source-checked evidence and qualification rules are unchanged. See [UX guide v2 adoption](docs/UX_REFACTOR_GUIDE_V2.md).

## Evidence-first landing page — foundation v0.15.0

The local dashboard now opens with a **49-system evidence register**. For each repository, it shows six categories (Tests, Security, Architecture, Implementation, Integration and Production), the 86 **unscored** architecture/security practices, and its documented/proposed Kristal component bindings. A checkmark is reserved for **reviewed, original-source-verified documentary claims** or clearly labelled **historical CI success observations at the observed SHA**; neither is a blanket security or production certification.

The historical reviewed report supports 10 scope-limited documentary stages (including two applications sharing one local E2E run); three GitHub Actions last-run success observations match the October 28 snapshot SHA. **Neither establishes the result of an unobserved test or a current-HEAD success**. Public GitHub Pages displays no private validation results. Read [the evidence-first method](docs/EVIDENCE_FIRST_HOME_V015.md).

## Dashboard evidence counter clarity — v0.14.1

The local dashboard uses **evidenced stages / 245** as the primary qualification indicator. Reviewed-but-unproven stages appear as **to document**, not as qualified. All five stage bars separately display supported and to-document counts. The latest dated campaign panel explicitly distinguishes the **frozen campaign state** from the **current private registry**; previously created ZIP campaigns are immutable. The original source-adjudicated conclusions and local review behavior remain unchanged.

## Owner-requested documentary adjudication — v0.14.0

The owner explicitly requested **automatic recognition of source-reviewed conclusions**, without manual approval of the same evidence. On first launch, a strictly source-checked, 2026-10-30 review merges **10 source-supported, scope-restricted conclusions** and **235 cases `À documenter`** into the private local qualification registry. Existing entries always win; any existing registry is backed up before a one-time atomic merge. It is idempotent. All supporting original documents can be opened in the private review viewer. No live GitHub HEAD, source scan, test execution, or universal certification is inferred.

Eight of the supported cases are four narrow stages **for each of Konnaxion and Orgo**, derived from the **same** historical local E2E on 2026-09-21 for only `governance.decision.execute/1.0.0` and `accountability.impact.publish/1.0.0`. Two additional **specified-only** cases concern the frozen historical EncyKlopedia v6 and Da’at v6 boundaries. No production case is supported, and none of the original documents establish owner clone SHAs. These are historical documented capabilities, not whole-application maturity grades.

Old immutable campaign ZIPs remain unchanged and may still display `0/245`. **Create a new dated campaign** to freeze the review; existing owner decisions are never overwritten. Details and verification method: [Dated documentary adjudication](docs/EXPERT_DOCUMENTARY_ADJUDICATION_2026-10-30.md).

## Private evidence automation and dated progress — v0.12.0

In **Campagnes datées**, discover already-generated **JUnit, coverage and SARIF** reports from a selected clone or local folder references in an existing `audit.json`. Discovery uses a strict directory/filename allowlist and checks the Git remote identity; it never executes tests, recursively scans source, uploads evidence or mutates repositories. **Confirmation is required before attaching any private report bytes.** If a report changes after discovery, campaign creation refuses the capture until it is reviewed again.

The local atlas now shows a **latest-campaign summary**, five separate manually supported stage bars and a comparison with the previous campaign. Application cards link to their historical private records, frozen Engineering Profiles, reports, recorded commit and SHA-pinned GitHub ZIP link. Comparisons distinguish added/removed report bytes using their content hashes; they are documentary progress, not automatic certification. Existing archives and the stable Windows progress bars remain compatible.

See [Evidence automation and dated progress](docs/EVIDENCE_AUTOMATION_AND_PROGRESS_V012.md) and [Private compliance campaigns](docs/PRIVATE_COMPLIANCE_CAMPAIGNS.md). The public GitHub Pages site never accesses these local records.

## Non-flashing Windows progress — v0.11.1

The Windows `.pyw` interface now uses steady, **determinate progress bars** instead of animated indicators. In **Campagnes datées**, batch collection displays completed repositories and a percentage; immutable campaign creation shows the number of repository snapshots processed and the verification/publishing phases. A successful capture ends at 100% only after its ZIP and checksums have been verified.

Subprocess invocations for `git`, optional `scc`/Lizard/Ctags, dashboard publication, and CLI work use Windows `CREATE_NO_WINDOW` plus hidden startup settings, preventing transient command-window flashes. Confirmation prompts and external Git credential-manager UI may still appear when a user intentionally requests those actions. Existing evidence, read-only behavior, and public/private data separation are unchanged.

## Reliable evidence campaigns and collection — v0.11.0

The **Campagnes datées** tab is now both a private archive and a controlled evidence-collection workstation. It remains fully independent from GitHub repository history and public GitHub Pages. The app does not publish campaign files or private review decisions.

- **Measure one local Git clone** with **Mesurer ce clone**, or reuse paths from an *existing* `audit.json` with **Mesurer clones de l’audit**. The collector refuses to attribute results to a repository without a matching, credential-free GitHub `origin`. There is no new ecosystem-wide audit or network call.
- **Default Git-only measurement** observes HEAD, tracked worktree changes, tracked file quantities and sizes, language-extension counts, standard documentation markers and GitHub workflow counts. It stores **aggregates only**, never source filenames, source code or local paths. No application code or tests are executed.
- **Optional, explicit static tools** (`scc`, Lizard and Universal Ctags) measure code size, function complexity and symbol categories if installed. Missing/unsupported tools are recorded as *unknown/unavailable*, never as failures. Each invocation has a timeout, captures bounded output and returns only aggregated results. Cancel a batch between repositories.
- Collected reports are created under `%LOCALAPPDATA%\kOA-GitHub-Audit\evidence_runs\` and automatically staged as **explicit attachments** for the *next* campaign. They are not silently uploaded or retroactively attached to past campaigns. Review the reports before sharing any campaign ZIP.
- **Preflight size, count and per-file limits** ensure a new campaign meets the same constraints as its reader. The ZIP is completely validated before finalization, then published without overwriting an existing campaign. A separate SHA-256 sidecar provides corruption detection (not a cryptographic signature).
- **Click evidence attachments** directly on each dated app page; Markdown, JSON, XML, HTML, SARIF and text are shown as escaped text; PDF and any original files can be downloaded as attachments. No evidence HTML is executed. 
- **Compare the previous and latest campaigns** in the local dashboard, with stage-by-stage manual-evidence bars, added/withdrawn evidence counts, reviewed-practice changes and documented Git revision changes. Unassessed does not mean failed.
- The app separates the old audit SHA, the locally verified current SHA and any collector-reported SHA. **Engineering Profiles from ZIP snapshots remain independent**, even where the Git commits agree; there is no automatic certification or proof-to-source identity assertion.

See [Private compliance campaigns: safety, collection, version provenance and comparison](docs/PRIVATE_COMPLIANCE_CAMPAIGNS.md) for details.

## Dated compliance campaigns — v0.10.0

A new **Campagnes datées** tab creates immutable-by-convention, integrity-checked local ZIP snapshots containing the current manual qualification decisions, eligible frozen Engineering/Security Profiles, existing audit counters, a frozen Kristal relationship projection and recorded Git revisions. Existing audit reports can be imported **without rescanning**. Attach JUnit, coverage, SARIF or supporting evidence explicitly when needed; files remain private.

From the local dashboard, click **Campagnes de conformité** to view the historical timeline, open a frozen Engineering Profile and follow full-SHA links to an earlier commit or to download that revision as a ZIP from GitHub. These SHA links are **not verified online**, and may fail if the commit becomes unreachable; the campaign itself never downloads, changes or uploads repository code. No certification is inferred from static observations, code size or CI configuration.

Private archives are saved in `%LOCALAPPDATA%\kOA-GitHub-Audit\campaigns\`, independently of the extracted app ZIP. They are **not included in GitHub Pages publishing**. Detailed workflow and limitations: [Private compliance campaigns](docs/PRIVATE_COMPLIANCE_CAMPAIGNS.md).

## Ecosystem command center — v0.9.2

The main dashboard is now an interactive **application atlas**, inspired by
`kOA-Digital-Ecosystem` authority and contract maps. It supports two
map views: documented system flows and an interactive **49-repository
constellation**. Selecting an application shows its measured Engineering Profile
(if available), public repository, and five independent qualification stages.

**Engineering Profiles are clickable and readable.** On GitHub Pages each of
the 12 measured in-scope repositories has a public-safe engineering report
(`docs/engineering/<repo>.html`), including footprint, languages, configured
controls, provenance, and limitations. In the **local preview** the link
opens the original full Markdown profile, read directly from the application.
A 13th supplemental profile is preserved locally, outside the official 49.

Five progress bars track **manual evidence** for specified, implemented,
qualified, integrated, and production separately. The local preview reads
status-only assessments without exporting proof text or scope. The public
site shows qualification as **unpublished** rather than inventing completion.

In the Windows launcher, start with the **Écosystème** tab and click
**Ouvrir le centre de pilotage (carte + profils)**. No rescan is required.
All original audit and certification functions remain in secondary tabs.
See [`docs/ATLAS_SOURCE_AND_METHOD.md`](docs/ATLAS_SOURCE_AND_METHOD.md).


> **Default operation is local, read-only, and token-free.** The application inspects existing local Git working trees without cloning, fetching, executing project code, changing source repositories, or requiring a GitHub API token.

## What this project does

The audit repository provides a single place to **observe and review** the kOA Digital Ecosystem. It uses a bundled reference inventory of **49 repositories** without claiming that this inventory is live or that every repository has been inspected.

| Capability | What you get | Important boundary |
| --- | --- | --- |
| **Local audit** | Inventory of Git working trees, workflow/configuration indicators, bounded static checks, JSON/CSV/Markdown reports | Does not execute CI, CodeQL, tests, or CVE lookups |
| **Evidence triage** | Targeted rechecks of existing findings and a sanitized evidence ZIP | No raw source or secrets copied into the ZIP |
| **Engineering & security profiles** | Local Markdown profiles by repository, imported through the launcher | Engineering scale is **not** a quality or release-readiness score |
| **Manual practice checklist** | 33 architecture + 53 security practices with four explicit review states | Similar names, counts, missing controls, duplicates never score projects negatively |
| **Qualification milestones** | Specified, implemented, qualified, integrated and production-proven — each with declared scope and evidence | No automatic grade or production claim; assessments stay on this PC |
| **Ecosystem atlas** | Interactive 12-owner conceptual contract map, 49-repository constellation, per-application detail and clickable Engineering Profiles | Public-safe reports; manual qualification is local only |
| **Dated compliance campaigns** | Freeze private evidence and reviewed decisions, validate SHA-256, open past profiles and pinned commit ZIP links | Not a test run, live certification or long-term GitHub retention guarantee |
| **Historical diagnostics** | Metadata imports from existing kOA diagnostic tool families | Historical outcomes remain separate from current observations |

The application uses the kOA brand color **`#1e6864`** and the supplied logo in the dashboard.

## Quick start — Windows

**Requirements:** Windows and Python **3.11+** with Tkinter. Git for Windows is only required for optional GitHub publication or certain Git metadata operations.

1. Download and **extract the complete ZIP** into a normal folder. Do not run the launcher inside the ZIP.
2. Double-click **`kOA_GitHub_Audit_Launcher.pyw`**.
3. The initial **Écosystème** tab contains the main action **Ouvrir le centre de pilotage (carte + profils)**.
4. Switch between the **documented conceptual contract map (12 owners)** and **the full 49-repository constellation**. Select an application to see its detail.
5. Click **Voir l’Engineering Profile** to read the original local Markdown report (if available). The public Pages version offers a safer, condensed report.
6. Review evidence-based stages and patterns in **Certification & profils**, or browse the private **Registre des 49**. The dashboard refresh button reflects these local status changes.
7. Use **Audit local**, **Vérification + ZIP**, and **Rapports** only when you need a new inspection or targeted analysis. No rescan is necessary to open existing profiles.

If the launcher does not open, run **`DIAGNOSTIC_LAUNCHER.cmd`** for troubleshooting. Since v0.6.1, the local preview server handles Windows `pythonw.exe` without console output.

## Engineering and security profiles

The **Certification & profils** tab covers the 49 repositories in the bundled inventory, plus one explicitly registered supplemental profile, and reads:

```text
profiles/
├── catalog.json                         # 86 catalog entries
├── library/                             # Source pattern Markdown
├── repositories/
│   └── <repository-name>/
│       ├── ENGINEERING_PROFILE.md
│       └── SECURITY_PROFILE.md
└── templates/                            # Templates for future profiles
```

**New in v0.8.0:** `EP.zip` provided **13 repository code snapshots** (captured 2026-10-29). Every snapshot now has an engineering profile derived from the RepoSurveyor 1.0 survey engine, an `ENGINEERING_METRICS.json`, and a `PROVENANCE.md`. **12** repositories belong to the 49-repository inventory. The additional `Konnaxion-Universe-Worlds-Manager` is selectable but explicitly **supplemental**; this does not enlarge the governed inventory. Start with [the index of measured profiles](profiles/ENGINEERING_PROFILE_INDEX.md).

The profiles measure the extracted snapshot content, **not live Git state**. Optional `scc`, Lizard and Ctags metrics were unavailable here, so cyclomatic complexity is marked unknown. Static test declarations are not executed tests and configured controls are not proven successful. The pre-existing September 2026 Konnaxion profile remains archived as historical evidence; it must not be compared as though it measured the same snapshot.

The bundled catalog includes **33 architecture patterns** and **53 security patterns**. Each entry can be marked:

- **Not assessed** (`Non évalué`) — default; no conclusion has been made.
- **Not applicable** (`Pas applicable`) — the reviewer considers it outside the repository's scope.
- **Needs improvement** (`À améliorer`) — improvement is warranted.
- **Applied** (`Appliqué`) — the reviewer has evidence supporting implementation.

Add an explanatory note or evidence reference where useful, without including passwords, tokens, or private material. Three explicit practice decisions (`Pas applicable`, `À améliorer`, `Appliqué`) require a short rationale or evidence reference; the default is never counted against a project. Manual assessments are stored **outside the extracted application** at `%LOCALAPPDATA%\kOA-GitHub-Audit\profiles\assessments.json` so replacing the app ZIP does not overwrite them. They are **not published by the dashboard button**.

There are **13 measured Engineering Profiles** (12 in the official inventory, plus one supplemental project) from the user-supplied October 29 snapshots, including Konnaxion, Orgo and kOA-Linux-Koali. See [the measured profile index](profiles/ENGINEERING_PROFILE_INDEX.md); the September 2026 Konnaxion profile is preserved separately as historical material.

No missing profile or unreviewed practice is silently classified as compliant. An `ENGINEERING_PROFILE.md` describes **engineering size/surface**; it does not establish feature completion, code quality, security certification, or release readiness.

For adding profiles, select the repository and profile type, then **Importer .md** in the tab. A profile is installed under **this audit application only**; audited source repositories stay unchanged.

## Certification and continuous improvement

The application's **Certification & profils** tab is governed by the user-provided ecosystem maturity map, which keeps five stages separate: **specified / architected**, **implemented**, **tested / qualified**, **integrated**, and **production-proven**. No engineering metric or static finding automatically marks a stage achieved or failed. Each claim requires explicit human review, a scope and evidence; a qualified local test never turns into a production certification.

The private **Registre des 49** tab summarizes all 49 inventory repositories without calculating a global score: five independently attested stages, engineering-profile availability, reviewed practice count and manually identified improvement areas. Double-click a row to open its detailed record. **Not assessed** and **Not applicable** never become failures.

Local qualification records are stored separately at `%LOCALAPPDATA%\kOA-GitHub-Audit\profiles\qualification.json`. They remain on the user's PC, are not included in the public dashboard, and do not modify source repositories. Read [Certification and Continuous Improvement](docs/CERTIFICATION_AND_IMPROVEMENT.md) for the source-derived model and treatment of false positives.

## Interactive dashboard and GitHub Pages

The primary `docs/index.html` is an **interactive application directory and atlas**, not a grade or vulnerability scoreboard. It provides the source-grounded system map and 49-repository constellation, allows applications to be selected, and opens directly readable Engineering Profiles.

- **Local preview:** in **Écosystème**, click **Ouvrir le centre de pilotage (carte + profils)**. A loopback-only server provides the full local profile Markdown and current **status-only** qualification registry. The free-form evidence references, notes and scope are **never** exposed through its JSON endpoint.
- **Public GitHub Pages:** `docs/engineering/<repo>.html` contains only allowlisted summary measurements, without private file paths or original Markdown. The site now includes **the names of the 49 public repositories** and documented conceptual roles, because the requested map must identify the applications. Users should review this explicit new public scope before publishing.
- **Completion graphics:** five bars show separately specified, implemented, qualified, integrated and production-proven statuses. Each state requires user review. On public Pages qualification is displayed as **not published**, never as zero-quality or failed completion.
- **Coverage:** the current bundled data shows **12/49 measured engineering profiles** and the last supplied local audit covered **47/49 repositories**. These count different kinds of evidence. Neither indicator is a test pass rate or product completion percentage.
- **Archived diagnostics:** the previous scan summary is retained as `docs/observations.html`, secondary to the application journey. Legacy false positives, filename matches, similar repositories and unknown API states are not automatic failures.
- **Publish:** **Publier sur GitHub** asks for approval and uses the configured Git credentials. It pushes an allowlist of generated atlas files and profile pages plus aggregate audit JSON to the dedicated **audit repository only** (never source checkouts, never force-push, no raw reports). GitHub permissions may block publishing. If needed enable GitHub Pages under **Settings → Pages → Source: GitHub Actions**.

The browser reloads the publication data when requested; no remote page can inspect your `C:\mycode` folder. The GitHub Wiki is a separate service. See [atlas sources and public/private boundaries](docs/ATLAS_SOURCE_AND_METHOD.md) and [dashboard instructions](docs/DASHBOARD_FR.md).

## Command line

Run these commands from the extracted project root:

```powershell
# Inventory without a scan (offline)

## kOA-Diag private handoff — stabilized A19.2

For current operation see [A18 private readiness and acceptance recipe](docs/ALIGNMENT-OBSERVATORY-A18.md). Preserve the approved local importer and minimal private projection. No scan or publication just to verify receipt; no qualification inferred from import. A19 has no Audit projection. Do not add another layer without a demonstrated operational requirement.
python -m koa_audit local-plan --root "C:\mycode" --max-depth 4

# Full local audit: reports are written on your PC only
python -m koa_audit local-audit --root "C:\mycode" --max-depth 4 --out reports

# Targeted recheck of existing results (offline)
python -m koa_audit local-triage --root "C:\mycode" --audit-json reports/audit.json --out reports/triage.zip

# Regenerate public-safe data from an existing report (no scan, no push)
python -m koa_audit dashboard-publish --audit-json reports/audit.json --out docs

# Optional publication via existing Git credentials
python -m koa_audit dashboard-sync

# Run the repository's test suite
python -m unittest discover -s tests -v
```

Selected options: repeat `--root` for multiple folders; use `--limit` for a pilot; use `--max-files` to adjust the per-repository inspection budget; use `--only-inventory` to skip locally discovered repositories outside the bundled 49-repository inventory. The older `audit` and `plan` subcommands access the **remote GitHub API** and are optional; they are **not** required for local auditing.

## Understanding results

- **`INSPECTED_NO_PATTERN_MATCH`** means no configured static pattern matched the inspected content — **not** that a repository is secure.
- **`REVIEW`** means a heuristic finding should be checked in context; not a negative certification status.
- **`OBSERVED_INFORMATIONAL`** means informational observations only (for example, an `.env`-style filename or a workflow action referenced by a tag). This is **not an incident**.
- **`PARTIAL`** means the inspection had limitations, such as files above its scanning budget.
- Missing CodeQL/CI/security-alert data is **unknown**, not zero and not passed.
- The **manual compliance checklist** is independent of these automated observation statuses.
- Historical diagnostics retain their provenance and never replace new audit findings.

> A known false positive should be resolved by **targeted triage**, not by rerunning the complete 49-repository audit. In the October 2026 `Konnaxion-Capsule-Manager` investigation, the older generic `verify=False` rule produced six false TLS alerts. The improved v0.4.1 rule identifies HTTP/TLS contexts more precisely; separate HTTPS health-check behavior still requires its own review.

## Project structure

```text
koa_audit/            # Local scanner, triage, reporting, profiles, dashboard
profiles/             # Pattern catalog, original pattern library, repository profiles
wiki/                 # English GitHub Wiki page sources (publish separately)
docs/                 # GitHub Pages site and reference documentation
config/               # Historical diagnostic catalog
data/                 # Reference inventory snapshot and provenance
tests/                # Automated tests
reports/              # Local generated reports (ignored by Git)
```

## Documentation

- **[Wiki home](wiki/Home.md)** — English user and maintainer guides (source files, usable without publishing).
- **[Wiki quick start](wiki/Quick-Start.md)** — Windows setup and main workflows.
- **[Certification framework](wiki/Certification-and-Continuous-Improvement.md)** — evidence-scoped milestones and conservative scan interpretation.
- **[Profiles and checklist](wiki/Repository-Profiles-and-Checklist.md)** — importing reports and recording assessments.
- **[Dashboard and publishing](wiki/Dashboard-and-Publishing.md)** — preview, publication, and privacy.
- **[Troubleshooting](wiki/Troubleshooting.md)** — Windows launcher, preview and Git publishing problems.
- [Existing technical documentation](docs/ARCHITECTURE.md) and [French UI guide](docs/LAUNCHER_FR.md).

**GitHub Wiki publication:** `wiki/` is a set of ready-to-use Wiki Markdown pages, not an automatically published GitHub Wiki. GitHub Wikis are separate repositories. See [Wiki-Publishing](wiki/Wiki-Publishing.md) for the one-time setup and safe publishing steps.

## Security, governance, and license

This audit repository has **no authority to change source projects, approve releases, or certify security**. The `kOA-Digital-Ecosystem` repository retains inventory/governance authority; specialized diagnostics retain their own qualification meaning. The application does not replace CodeQL, advisory-database analysis, secret scanning, or production tests. See [SECURITY.md](SECURITY.md).

**No open-source license has been selected.**


## Local Kristal kOA Ecosystem source (v0.9.1)

The Windows dashboard now reads the **canonical Kristal catalogs directly** from your
local repository, without copying them into the public GitHub Pages site.

Default directory (editable in the **Écosystème** tab):

```text
C:\mycode\Kristal\locals\Kristal-kOA-Ecosystem
```

Use **Vérifier Kristal** to check the source, then click **Ouvrir le centre de
pilotage**. In the browser, choose **Kristal canonique · 49 dépôts** and select
an application. The **Kristal (local)** detail tab shows the repository's
canonical description, explicitly linked components, and their sourced/claimed
relations. **Actualiser** reloads these catalogs; no repository-wide audit is run.

The local reader uses three primary catalogs:

- `knowledge-base/sources/repositories.json`
- `knowledge-base/sources/components.json`
- `knowledge-base/sources/relations.json`

It also reads the optional `contracts.json`, `capabilities.json` and `source-registry/source-registry.json` for aggregate context. This never implies that contracts have been exercised or validated.

**New in v0.9.2:** The **Kristal canonique** view distinguishes (1) explicit repository/component references, (2) candidate associations supported by an exact normalized component name/ID or a rare shared GitHub source reference, and (3) repositories with no candidate. A candidate component can be opened in the application's local detail pane, where its semantic relations are labeled *unvalidated*. No candidate is promoted to a canonical link, a confirmed integration or a certification. No action is required to run a new scan. See [Kristal enrichment](docs/KRISTAL_ENRICHMENT.md).

These are editorial canonical inputs in Kristal; generated `views/`, the portable
state, `.kristal/v8`, `.kristal/v9` and local paths are **not** used as new evidence.
Repository matching is exact by GitHub `owner/repo`, so 49 official repositories
can be reconciled while component links remain explicitly limited to the ones
actually present in the graph. A semantic relation is **not** a proven runtime
integration, passed test, or certification.

`KOA_KRISTAL_SOURCE` may override the default for a session. A selected source
folder is remembered outside the application under your local application-data
directory. The HTTP preview binds exclusively to `127.0.0.1`; its `/api/kristal/atlas`
endpoint returns an allowlisted local projection. Neither that endpoint nor the
Kristal catalogs are part of the published GitHub Pages artifact. If the folder
is missing, the bundled kOA map and Engineering Profiles still work.

## Private historical evidence review (v0.13.0)

The Windows launcher adds **Revue des 245**, a private, source-linked review of five qualification stages for each of the 49 official repositories. The owner-provided historical evidence is bundled under `private_evidence/` (Git-ignored, never published to GitHub Pages). The review exposes original documents, SHA-256 provenance, explicit limitations, and a **prepare-only** qualification workflow. **No review suggestion automatically becomes an evidenced claim.** A manually accepted reference is captured, with the original private review archive, in the *next* dated campaign. See [`docs/HISTORICAL_EVIDENCE_REVIEW.md`](docs/HISTORICAL_EVIDENCE_REVIEW.md).

## v0.21.0 — Automatic validations and simplified labels

The local dashboard automatically recognises the ten verified documentary stage conclusions from the authenticated review, even if they are not present in the private user registry. This is a **read-only presentation overlay**, not a mutation of archived campaigns or the user's existing decisions. Already verified JUnit suites receive the short badge `✓ Validé`; source-observed functionality receives `Présent dans le code`, and checks without a test result receive `À vérifier`. No manual click is needed for any verified result. See [Automatic validation rules](docs/VALIDATIONS_AUTOMATIQUES_V021.md).

## A18 — Private qualification readiness

The local observatory accepts an explicitly confirmed minimized readiness projection from kOA-Diag. It remains historical, PARTIAL / NOT_EVALUATED; no green or E2E certification. See [A18 private readiness observatory](docs/ALIGNMENT-OBSERVATORY-A18.md).

<!-- koa-public-audit-links:begin -->
**Public audit / Audit public** — [Validations / Validation dashboard](https://rejean-mccormick.github.io/kOA-Graph/index.html#validations) · [Dernier audit / Latest audit](https://rejean-mccormick.github.io/kOA-Graph/audits/latest/)
<!-- koa-public-audit-links:end -->
