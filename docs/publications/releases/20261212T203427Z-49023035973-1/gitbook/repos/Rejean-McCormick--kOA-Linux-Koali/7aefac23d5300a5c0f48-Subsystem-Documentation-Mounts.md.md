<!-- Filtered source: https://github.com/Rejean-McCormick/kOA-Linux-Koali/wiki/Subsystem-Documentation-Mounts | commit: a014d6b410b475fe227e3f0153bbae6e54ef0520 | SHA-256: e4ee580fe548ae11c0ce88c6bc6c70babfec2938e6754627ebebf73c81f754d9 -->

<!-- Explanatory wiki projection. Normative authority remains in the repository and subsystem documentation. -->

# Subsystem Documentation Mounts

> **Reading model:** The main path explains what the kOA ecosystem enables. The technical reference explains how kOA-Linux hosts, isolates, verifies, and operates those capabilities. Product-specific details remain in each subsystem's own documentation.

The repository reserves documentation mount points for independently maintained systems:

```text
docs/subsystems/konnaxion
docs/subsystems/orgo
docs/subsystems/sentient
docs/subsystems/semantik-architect
```

These paths may be directory junctions or symbolic links to pinned official documentation repositories. They are not copied into kOA-Linux as a second authority.

There is no UCKK subsystem mount because UCKK is an external Moodle platform. Product readers should normally use the public Wikis listed in [Related Wikis](Related-Wikis).
