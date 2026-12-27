---
name: unit-roundtrip
description: Review calculators and dimensioned exports for conversion drift, premature rounding and discrepancies between displayed and fabricated sizes.
---

# Unit Round Trip

Pick one dimension that drives a downstream decision, such as a clearance that decides whether two parts fit. Record the input text, parsed value, canonical unit, persisted value, printed value and decision. Locate the first place a rounded display string becomes input again.

## Three tests

- **No edit.** Enter a value that cannot be displayed exactly at the chosen precision. Toggle units twice, then repeat after saving and reopening. An untouched field should retain the original canonical quantity unless the contract requires quantization. Compare the dependent result too.
- **Real edit.** Edit one converted field and leave its neighbors alone. Change back. The edited field should use the new unit exactly once. Untouched fields should keep their precision. Include one old saved record with missing unit metadata and check the historical default.
- **Fabrication.** Recompute the assembly using the rounded parts someone can actually cut. Convert each part to a common unit first. Apply the specified joint, overlap, kerf and tolerance rules only where they belong. If the contract gives no tolerance, report the discrepancy and leave acceptance open.

Use independent arithmetic. Length scales by the conversion factor, area by its square and volume by its cube. With three 100 mm parts rounded separately to the nearest 1/16 inch, each becomes 3 15/16 inches. The stack is 300.0375 mm. A 300.02 mm opening changes the fit verdict even though each displayed part looks reasonable.

Report the shortest reproduction, exact versus displayed values with units, resulting decision and the first responsible code location. Suggest a regression assertion on saved state and another on exported dimensions.
