---
name: privacy-canary
description: Review public reports, dashboards, exports and shareable bundles for unintended disclosure using synthetic marker values and a field allowlist.
---

# Privacy Canary

Define the intended audience and allowed fields before testing. Identify every output boundary, including hidden markup, embedded state, downloaded files, logs and caches delivered with the artifact. Use a dedicated synthetic fixture. Keep actual personal data and credentials out of the test.

Give each excluded field a distinct synthetic marker such as CANARY_PROFILE_7F or CANARY_PATH_2A. Give a permitted field its own control marker or a distinctive count. First demonstrate that the fixture reached the actual serializer. If the control is missing, a clean scan is inconclusive.

1. Inspect the generated artifact as delivered. For HTML inspect script data, comments, attributes and hidden elements as well as visible text. For documents check metadata and underlying parts. Inspect archive members in a controlled temporary location only when appropriate.
2. Run the bundled **scripts/check_markers.py** against explicit synthetic text outputs. Example invocation from the skill folder

       python scripts/check_markers.py fixture.html --control COUNT_731 --deny CANARY_PROFILE_7F --deny CANARY_PATH_2A

   It reads one UTF-8 file and checks literal, URL-escaped, HTML entity and JSON Unicode escaped forms. Exit 0 means the control appeared and no listed marker was found. Exit 1 means a forbidden marker appeared. Exit 2 means invalid input or absent control. It emits marker positions in argument order, never file contents. Compressed, binary, split or arbitrarily transformed data requires separate inspection.
3. Repeat with an error response, stale fallback and partial record. Inspect serialization before rendering. Prefer constructing the shareable object from approved fields so a new source field stays private by default.
4. Verify the released artifact still contains the intended aggregate. Report channel and field category with synthetic evidence. Never infer full confidentiality from an absent marker.
