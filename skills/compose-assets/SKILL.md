---
name: compose-assets
description: Compose approved graphical assets while preserving approved scene direction, palette, spatial relationships, texture, density and context. Default to scene-lock when an approved whole scene exists; use asset-only composition only for new scenes.
---

# Compose Assets v0.2 — Scene Lock

## 1. Approval hierarchy
- Source reference informs initial exploration. Approved full-scene artwork is the primary master for composition, color, saturation, value, texture, perspective, density and narrative. Approved asset sheet is a secondary master for local substitutions; approval of a sheet is not approval of a whole-scene arrangement.
- Preserve immutable masters and hashes. Never recreate an approved scene on a blank canvas merely to make it layered. Do not confuse per-asset pixel integrity with scene fidelity.

## 2. Choose mode
- scene-lock (default when a scene has been approved): retain the exact full-scene base, identify specific failing regions, and make localized corrections or substitute individually approved assets only where needed. Preserve outside-mask pixels, original framing, aspect ratio, positions, scale, overlap, contact with ground and background continuity. If replacement differs in color from the scene, flag the conflict and ask permission to adapt the replacement only; never silently recolor the scene or approved asset master. A flat base plus editable correction layers is acceptable; do not claim fully separated original layers.
- new-scene: compose individual approved assets into a new arrangement only if user requests a new scene or no scene master exists. Establish a layout plan and preview before full build: focal points, perspective, ground planes, foreground/middle/background, occupied area, negative space, occlusion, relative scale and color distribution. Do not present a new scene as a faithful revision.
- full layered rebuild: only if specifically requested; use approved scene as spatial template, review masks, reconstruct hidden areas separately and explicitly report approximation. Preserve original raster master.

## 3. Validate contextual color and integration
- Compare the complete render with the approved scene at equal display size and crop. Evaluate not only pixel color but dominant hue area, saturation and value distributions by hue, contrast, negative space, texture continuity, density, visual weight, asset scale, perspective, silhouette, contact and occlusion. HSV aggregates are diagnostic, not a proof of visual fidelity; compare matched regions where feasible.
- In scene-lock, enforce exact pixel equality outside authorized edit masks in common color space. Use local corrections only. Preserve original background/texture, no global filters or generative restyling. If a generated patch drifts outside the selected region, clip to the reviewed mask and check seams. If a new patch cannot be integrated naturally, retain the original and report the failed test.
- In new-scene mode, avoid flat invented backgrounds that erase the reference's material character. Establish scene-level palette weights and background tone before placing assets. Judge placement and relative color against the approved scene, not just isolated sheet.
- Do not silently normalize colors of an approved asset. If contextual matching requires changing replacement asset colors, present a local variant with original retained and obtain approval.

## 4. Deliver
Use polish-assets asset-lock for finishing. Deliver original, edited preview, masks, layer manifest and actual editable layers when appropriate; distinguish flattened base and movable correction layers. Compare before/after. Mark failed results as rejected, not accepted. No unauthorized publication.

## Pilot lesson
Casa Natureza: user approved Expand Assets scene and individual asset sheet. Whole-scene regeneration and blank-canvas composition failed to preserve the approved direction. The latter retained crop RGB but introduced flatter backgrounds, detached objects and different contextual color balance. The correct next test is a localized scene-lock repair of one asset, not another full rebuild. Technical scene-lock preservation was tested with a single dog: whole-asset replacement left overly smooth background, whereas a selective facial patch changed 674 pixels and zero outside its support mask. Visual user approval is pending. Prefer the smallest viable internal correction; avoid reconstructing hidden background unless necessary. See creative-director/VALIDATION.md.
