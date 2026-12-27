---
name: test-delta
description: Compare test results before and after a change, especially when a suite already fails or a targeted pass may hide lost coverage.
---

# Test Delta

Record revisions, runtime, test selection, fixture versions and runner exit status. Compare the same suite on both sides in isolated environments when feasible. Preserve local changes. A truncated or aborted run cannot establish a clean suite.

Use stable IDs including suite, case and parameter set. Normalize final outcomes to pass, fail, skip or error. For retries record the attempt history separately. Compare failure signatures after removing only proven noise such as a temporary root. A different assertion under the same test name deserves review.

For machine comparison, prepare two UTF-8 JSON objects mapping IDs to outcomes. Example format

    {"math/volume": "pass", "phone/labels": "fail", "export/pdf": "skip"}

From the skill folder run

    python scripts/compare_results.py baseline.json candidate.json

The script classifies transitions. Exit 1 highlights failures, errors, missing tests or newly skipped coverage needing review. Exit 2 indicates unusable input. Exit 0 describes only the supplied records. Check runner totals and discovery filters separately. A renamed case appears as missing plus added until mapped with evidence.

Reproduce newly failing cases individually, then in original suite order. A solitary pass can implicate shared state. Re-run the relevant full suite after the fix when authorized. Report introduced failures, persistent failures with signature comparison, recoveries, lost coverage and any incomplete run. Avoid attributing a regression to the change solely because its test failed after the edit.
