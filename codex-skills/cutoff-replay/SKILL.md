---
name: cutoff-replay
description: Test point-in-time reports, replay engines, forecasts and backtests for future information leakage, late arrivals and revisions using paired synthetic histories.
---

# Cutoff Replay

Establish the question first. “What did we know at T?” needs the original availability of each version. “What is our best estimate for T today?” can legitimately incorporate later corrections. Record which contract the caller expects.

## Two histories, one past

1. Pin the cutoff T, time zone, observation identity and inclusive or exclusive boundary. Track event time, interval end, first availability and revision publication separately. Name the business event that selects T, such as acceptance rather than draft creation.
2. Build a tiny history A containing only versions available by T. Derive one expected value independently. For B, append an extreme future observation, a late arrival with an old event time and a revision to a prior observation. Change one at a time to isolate the first divergence.
3. Run the real reconstruction on A and B at the same T with isolated state. Compare value, status, contributing IDs and effective timestamp. Repeat B then A with a warm cache. If the past changes, inspect the join, cache key, fallback and any normalization over the whole dataset.
4. Advance beyond the new availability time. Confirm the changed observation can affect a relevant later result. A constant or empty implementation can pass the first comparison.
5. Remove the last eligible observation. Require the agreed missing-data behavior. Never fill the gap with a finalized aggregate spanning T.

Example fixture — at 10:01:30, the minute ending 10:01 closed at 101. The next minute eventually closes at 900. A closed-minute approximation can report 101 effective 10:01. Exact 10:01:30 reconstruction requires a contemporaneous partial observation. A correction published at 10:03 belongs only to later knowledge states.

Return the smallest A/B pair, first changed field, observed versus expected result and a test assertion. If publication history was discarded, explain what cannot be reconstructed.
