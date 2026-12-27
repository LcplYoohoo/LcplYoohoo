---
name: dashboard-counts
description: Audit dashboard counts, rollups and status tiles against source records, especially when retries, overlapping categories, stale snapshots or missing data can mislead.
---

# Dashboard Counts

Write a one-sentence contract for each number. Identify what one item represents, its stable key, the included population, time zone, cutoff, authoritative event and refresh time. Distinguish activity during a period from current state of the items created during that period.

## Reconcile a small fixture

Take a local or synthetic slice. Compute the expected set independently of the production aggregator. Compare the keys behind each count before comparing totals. Check for pagination, joins multiplying rows, duplicate delivery and an older update arriving late. Prefer an authoritative sequence when timestamps tie. Flag unresolved ties.

For a cohort of requests, try these events in order.

| Event | Unique sent | Confirmed | Needs action |
|---|---:|---:|---:|
| A sent, then retried under the same ID | 1 | 0 | 0 |
| B sent and awaiting owner action | 2 | 0 | 1 |
| A acknowledged twice | 2 | 1 | 1 |
| B resolved by owner, outcome pending | 2 | 1 | 0 |

This fixture counts a confirmation as a subset of sent. Adding all columns double-counts A. If the product counts attempts, use a separate attempt key and adjust the expected values.

## Check the last mile

- Exercise valid empty data, unavailable input, a partially readable group and a failed refresh after a good one. Require distinct zero, unknown, partial and stale states. Replay the same refresh twice.
- For generated pages, check the source, serialized payload and visible tile after regeneration. Inspect embedded data for unnecessary record details even when the UI only shows counts.
- Verify the drill-down uses the same keys and filters. For sensitive records use synthetic identifiers in the report.

Return the metric contract, expected and observed totals, smallest differing record set, and the stage that introduced the error. Identify the next observation needed when the data cannot support a claim.
