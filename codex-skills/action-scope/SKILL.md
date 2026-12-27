---
name: action-scope
description: Review multi-step forms, previews and bulk actions for mismatches between what users chose, what the confirmation says and what the application actually sends.
---

# Action Scope

Trace the normal flow from visible selections through client state, review screen, serialized payload and receiver defaults. Use inert fixtures or a stubbed transport for consequential actions. A source-only review should label inferred effects separately from observed requests.

Build a compact matrix with one row per action. Record supported filters, omitted-field semantics, operation type, confirmation text, payload and final target set. Check especially whether an empty list or a missing key means all, none, inherit or clear.

## High-value transitions

- Enter an optional value, choose Skip, then inspect review and payload. Repeat after Back and an explicit opt-in. Verify an existing saved value survives a merge when the user meant to leave it alone. Distinguish omission from deletion.
- Select only A from a fixture containing A and B. Preview, switch to another mode and open confirmation. If that mode ignores filters, require scope to be resolved before execution. A console message after confirmation is too late.
- Change the selection while confirmation is open, cancel, reopen and try a duplicate submit. The accepted action and target set should match the displayed revision. Check keyboard submission and the row-level shortcut too.
- Simulate a timeout after acceptance. Verify how a retry recognizes an already accepted operation before proposing an automatic retry.

Report one concrete mismatch per finding, the user's likely expectation, actual fields or target IDs, evidence location and a regression case. Redact values. If the receiver is unavailable, specify exactly which default remains unknown.
