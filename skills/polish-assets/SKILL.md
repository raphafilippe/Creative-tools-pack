---
name: polish-assets
description: Correct specific visual defects without damaging approved design. Use source-lock before approval and asset-lock after approval; preserve approved palette, saturation, contrast and texture.
---

# Polish Assets v0.2 — locked finishing

Choose mode explicitly. User-approved output takes precedence over original reference for all approved attributes. Never silently reinterpret approved art. Preserve provenance and immutable masters.

## Modes
- source-lock: before approval, compare with the source and correct only documented differences in color, texture, contours, proportions and construction.
- asset-lock (default after approval and composition): compare with the approved asset master. Lock RGB, hue, saturation, contrast, temperature, texture, proportions and line language. No global filters, color grading, enhancement, generative restyling or reference-based palette normalization. Only correct specified defects locally, using masks or separate replacement assets; retain untouched pixels outside the correction mask. If a structural correction requires a redraw, isolate the defective asset, propose/review the replacement and keep the original until approved.
- palette changes require explicit user authorization. Backgrounds and newly added elements may use colors sampled from the approved library; do not recolor existing assets to match them.

## Execution and gate
Inspect at intended size and enlarged. Review anatomy, edges, holes, malformed details and occlusion. For masking, preserve source RGB for retained pixels; alpha and geometric resampling may change edge appearance. No sharpening or smoothing by default. Render composited output from immutable assets using normal alpha-over, no blending modes or color transforms. Compare matched pixels before/after in the same color space; report what was actually tested, excluding resized edges or occluded regions where necessary. Check for unwanted white fringes. Never claim exact RGB identity in resized or blended pixels. Reject unauthorized shifts or whole-scene regeneration; disclose limitations and distinguish generated from extracted art.

Deliver master, localized variant if needed, preview and change log. Do not publish artwork without authorization. Protocol, not an installed automatic filter.
