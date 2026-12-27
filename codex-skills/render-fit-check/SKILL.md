---
name: render-fit-check
description: Compare a generated 2D or 3D drawing with its underlying geometry, dimension labels and exported plan. Use when a visually plausible render could conceal a fit or orientation error.
---

# Render Fit Check

Start with an asymmetric fixture. Choose unequal dimensions, an off-center feature and a known front face so a mirrored part cannot pass by symmetry. Record coordinate origin, axes, units and whether dimensions describe the exterior, interior or material centerline.

1. Build a small landmark table from the specification independently of the renderer. Include outer bounds, one feature center, both ends of a path and minimum clearance. Trace each to the solver, drawing and export. Mark missing observations.
2. Compare physical distances in model space. For the screen check, project landmarks using the documented camera or a known orthographic view. A perspective screenshot alone cannot establish physical length. Separate clipping or occlusion from absent geometry.
3. Change one input, then undo it. For a deliberate horizontal mirror across a panel of width W, center x becomes W − x and bounds [a,b] become [W − b,W − a]. Width and clearance to the mirrored edge stay constant. A camera orbit should leave the cut sheet invariant.
4. Inspect a narrow viewport and the normal desktop view. Check readable units, overlapping labels, cropped dimensions and whether overlays track the actual solved path. Compare the saved or printed export after the edit against the same revision.

Example smoke test — on a 400 mm panel an 80 mm hole centered at 90 mm spans 50–130 mm. Its mirror spans 270–350 mm. Both have 50 mm edge clearance. A label reporting 90 mm clearance has confused the center with the edge.

Give the first divergent layer, expected and observed coordinates, a reproducible fixture and the smallest test that catches the mismatch. State which views or exports you could actually inspect.
