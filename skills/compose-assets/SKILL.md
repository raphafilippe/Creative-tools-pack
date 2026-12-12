---
name: compose-assets
description: Create genuinely new scenes from approved asset libraries with coherent art direction, exact asset masters, layered editing and contextual color control. Scene-lock is an auxiliary mode for existing scene repairs.
---

# Compose Assets v0.3 — directed layered composition

## 1. Primary purpose and mode selection
- Default for a composition request with an approved asset library: new-scene. Build a new visual narrative, not a repair or recreation of a previous scene. If the user requests all assets, inventory and place every asset, and verify visible inclusion. Do not equate inclusion with successful artistic integration.
- Scene-lock: auxiliary mode only when the user requests preserving or correcting an approved full scene. Preserve outside-mask pixels and use the smallest viable local correction, as tested in Pilot B.
- Full layered rebuild: only when specifically requested. An approved raster scene is not a source of original separate layers.

## 2. Lock assets and study context
- Reopen actual approved sheet, isolated assets and approved scene (if present). Record IDs, dimensions, hashes, alpha masks, approval scope, reference grammar, hue/value/saturation distribution, texture and depth.
- Masters immutable. Use actual source files; never regenerate approved assets or the entire scene as a shortcut. Approve any new or substituted asset separately. Do not normalize approved RGB, contrast or saturation. Geometry, clipping, alpha masking and normal source-over blending only; interpolation alters edge pixels.
- The previous approved scene is a guide to artistic language and contextual color, not a spatial template for a new scene. New background and surface textures must be deliberately designed in that grammar; label them new.

## 3. Art direction before assembly
- Choose distinct narrative and canvas. Plan foreground/midground/background, focal zones, scale relationships, occupied and negative space, paths, ground planes, contact points and occlusion. Group objects by interaction rather than distribute like stickers.
- For each group, establish where figures stand, furniture contacts ground, vines attach to architecture and vegetation overlaps. Avoid unrelated fragments, floating objects, generic flat backgrounds, arbitrary repetition, perspective mismatch and isolated elements. Preserve organic density and handmade textures if observed.
- Plan contextual color: background hue, relative area of major colors, saturation/value relationships and distribution of bright accents. Compare with the approved visual language at equal display scale. Never use a global filter to force a match.
- Construct a preview with the actual files; review and iterate geometry and background before final export. If new backdrop requires generative work, make it a separate layer and keep approved assets unchanged. Do not claim perfect integration.

## 4. Build and review
- Use a manifest of asset ID, transform, z-order, dimensions, clip, layer name, source hash and any local mask edits. Preserve source masters separately; report actual masks or repairs.
- Review scene at thumbnail and full resolution: hierarchy, spatial continuity, density, color relationships, scale, perspective, contact, texture and silhouette. Review transparent edges and neighboring fragments. HSV aggregates are diagnostic, not a proof of style match.
- Polish via asset-lock; correct only specified local defects. For scene-lock, enforce zero changes outside authorized masks; for new-scene do not require pixel equality with a prior full scene.
- Technical gate: check masters unchanged, actual asset inclusion, export validity and layer reconstruction. Artistic gate: user reviews the new scene; reject or revise loose assembly even when technical gate passes.

## 5. Delivery
Provide PNG render, editable layers (OpenRaster or equivalent), manifest and source asset access if requested. Explain raster vs vector and unverified engines. No unauthorized publication. This is a supervised protocol, not a fully automated composition engine.

## Status
Pilot B demonstrated scene-lock technically. New-scene v0.3 was tested with 35 approved source files and a new outdoor garden arrangement; visual approval remains pending. See creative-director/VALIDATION.md.
