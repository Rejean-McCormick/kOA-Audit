<!-- Frozen source: https://github.com/Rejean-McCormick/KristalDiag/blob/7801f9395a12ad9fa30a99cca89bc7059a22b3c6/docs/LOCAL_FIRST_V513.md | commit: 7801f9395a12ad9fa30a99cca89bc7059a22b3c6 | SHA-256: 5962ca898089715e29ad08c0dacd51d5e8715dca3a982b8678d1e956b626e1d4 -->

# Local-first V5.13 — KristalDiag authority boundary

**Status:** candidate coordination note; owner instructions and exact pinned contracts prevail.

## Owned responsibilities

KristalDiag is a diagnostic/conformance observer for exact input builds and pinned Framework profiles.

## Required review and exclusions

Report failed and unverified gates precisely. C3 observations must not be represented as C1/C2 decisions, automatic publication or a different revision's qualification.

The canonical source is each owner workspace in `C:\mycode\Kristal\locals`. `kristal-public` is a derived hosted read surface, never a place for semantic corrections. diK's federated semantic key is `(namespace_id, KQ/KP)`; bare `KQ1001` is ambiguous. Wikidata Q/P are external, reviewed links, not replacement Kristal IDs. Labels, meanings, source provenance and additive revision history remain retrievable.

Manager `audit-local-public` compares declared canonical bytes and sync-manifest scope, not semantic correctness. Excluded local files stay excluded. A candidate can move through Kit private staging and C3 only after exact owner decisions; independent C1/C2 plus exact commit/policy approval are required for public push. No direct public edits, Git push or RuntimeSet activation are allowed by this note.
