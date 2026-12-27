---
name: rebuild-parity
description: Trace a generated dashboard, static site, packaged app or report from source through regeneration to the artifact users open. Use for disappearing fixes, stale builds and missing assets.
---

# Rebuild Parity

Map the delivery path using the actual shortcut, scheduled job, build command or package manifest. Record the source template, data provider, output path, bundled assets and consumer. Look for multiple copies with similar names. Identify the owner of each generated file before editing.

## Three observations

1. **Source.** Choose one stable behavior to follow, such as a working session link or a diagram with its labels. Record the target, expected state and one neighboring behavior that must survive. A matching string in a template may live in a dead branch.
2. **Artifact.** Use a supported isolated output or fixture when the real build reads private stores, sends messages or updates shared state. Generate twice with equivalent inputs. Compare parsed structure, link destinations, asset existence and relevant state. Normalize only known volatile fields, recording each exclusion. A fresh timestamp alone cannot establish parity.
3. **Consumer.** Open the delivered output through the customary entry point when authorized. Verify interaction and dependent assets from that consumer's environment. A server reaching itself establishes only an internal response. Distinguish a static preview, a dry-run route and an observed launch.

If a scheduler owns the output, verify after a natural refresh when practical. Check stale-cache behavior and an unavailable optional input with isolated data. Do not trigger production jobs merely to get a test result.

Return one row per checkpoint with revision or timestamp, expected invariant, observation and first divergence. An output-only patch that disappears on regeneration points to the producer. A correct artifact with stale UI points to the consumer path or cache.
