<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Authoring-Kit/blob/6f51f9a8dece9874e0a6b40ace18020c9a606e49/docs/33_ACTIVE_FEDERATION_V518.md | commit: 6f51f9a8dece9874e0a6b40ace18020c9a606e49 | SHA-256: 3732b05c84a68a037dcd30870f30418277a69cab3c5e602c12b4c9ecbb3eefe7 -->

# V5.18 — Canonical owner and active semantic federation

The Kristal Authoring Kit remains the sole canonical producer. This overlay
installs no new canonical writer. It reuses the V5.17 recoverable registration
and active-profile selection, then invokes the Manager's V5.16/V5.18 derived
inventory. An old revision or a lexical hint never becomes an approved
Wikidata exactMatch. The Authoring Kit's active profile, not a lexical score
or a database auto-selection, determines the four roles.

The V5.18 private SQLite index is disposable and does not grant an upload,
GitHub publication, C1/C2 qualification or RuntimeSet activation. For a
pending Kit transaction, use the documented `recover-v11` route; preserve
all older canonical bytes and history.

Integration entry point: `C:\mycode\kOA_Digital_Ecosystem\kOA_Digital_Ecosystem\scripts\apply_semantic_federation_v518.ps1`.
