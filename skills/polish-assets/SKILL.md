---
name: polish-assets
description: Review generated or reconstructed graphics against original reference crops and correct specific visual artifacts while preserving the source's authentic design grammar.
---

# Polish Assets — v0.1 (experimental)

Use after expand-assets or rebuild-assets. Purpose is visual craft, not to disguise origin or bypass provenance. Preserve original generated files, metadata when present, and distinguish generated/reconstructed assets.

## 1. Diagnose before editing
Compare source crop and candidate at intended physical size and enlarged. Inspect silhouette, hierarchy, negative space, edges, lines, fills, color, micro-detail, texture, typography and structure. Name each discrepancy and severity. Do not impose a generic anti-AI look: a smooth clean reference should remain smooth; an irregular collage should remain irregular. Reject structural mismatch and regenerate rather than cosmetically filtering it.

## 2. Correct only observed differences
- Composition: match relative scale and density; remove invented decoration. For geometric marks, use real vector paths; preserve intended asymmetry. For lettering, construct actual glyphs or use licensed fonts; avoid generated pseudo-text.
- Contours: review alpha mask on light/dark backgrounds; clean halos, stray pixels, malformed edges; preserve holes, fine strokes and original texture. Use manual masking or extract-assets helpers.
- Color: sample comparable foreground regions and correct selective colors toward measured source roles. Keep original contrast and tonal relationships; don't globally posterize photos or indiscriminately desaturate.
- Texture: remove spurious diffusion noise, plastic shine and unintended gradients only if inconsistent. Add texture only if verified in source; match scale, direction and opacity. No default sepia, aging or artificial grain.
- Structure: inspect petals, leaf junctions, architectural perspectives, repeating pattern boundaries and border spacing for impossible or inconsistent details. Regenerate or redraw affected areas, not just sharpen.
- Export: preserve dimensions and alpha. Trace only appropriate assets, review rendered SVG; no automatic conversion of detailed photographic subjects to vectors.

## 3. Quality gate
Compare source / raw candidate / corrected candidate at 100% and intended layout scale. For each criterion mark pass / revise / reject or not assessable. Report actual techniques used, whether edit was executed, and limitations. If a candidate misses the medium, silhouette or composition, reject regardless of color match. Never claim exact fidelity, detector evasion or recovered hidden information.
Deliver accepted master, optional transparent PNG, actual SVG only where appropriate, and comparison. Do not publish third-party assets without rights.

Status: v0.1 is a documented review and correction protocol, not an installed filter or automatic AI-detection system. Requires appropriate image editing/generation tools for execution.
