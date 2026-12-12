<!-- Frozen source: https://github.com/Rejean-McCormick/KristalDiag/blob/7801f9395a12ad9fa30a99cca89bc7059a22b3c6/docs/DRIVER.md | commit: 7801f9395a12ad9fa30a99cca89bc7059a22b3c6 | SHA-256: f6f7328a981ca60c205c5dc21c6f71fa34244045dc8e49db08865702dc87e92f -->

# Implementation driver

Static artifact qualification is read-only. Executable implementation behavior uses a narrow opt-in bridge: `kristaldiag-driver.json`.

```json
{
  "schema": "kristaldiag.driver.v1",
  "implementation": "My implementation",
  "claimed_profile": "V9-Full",
  "actions": {
    "self_test": {"argv": ["python", "-m", "myimpl", "self-test"]}
  }
}
```

KristalDiag never invokes driver actions unless `--allow-exec` is supplied. Commands are direct argv arrays, `shell=False`, with bounded timeouts.

Allowed v9-oriented action names include `read_v9`, `commit_v9_artifact`, `commit_v9_state`, `validate_v9_derivation`, `validate_v9_materialization`, `publish_v9_state` and `activate_v9_state`. A target need not implement every action; profile qualification only uses executable actions where a check explicitly requests them.

Historical actions and A→B→A interop remain supported.
