---
name: creative-director
description: Coordinate the Creative Tools Pack for a visual reference: inventory applicable skills, ask the user which actions to perform, route extraction/reconstruction/expansion/polish/export/composition, and validate the results.
---

# Creative Director — v1.2 workflow (experimental tools)

## Reference intake
1. Reopen the actual reference (image, video, site or document); use only the portion the user selects. Do not infer visual properties from a title or description. If the source is inaccessible, report this; an exploratory draft from text is not a fidelity test.
2. Read the current repository's skill catalog and relevant SKILL.md files. List every applicable capability, explain how it applies to this specific reference, and flag prerequisites, unavailable engines and optional combinations. Ask which actions to perform before creating, unless the user already authorized an action or requested a direct continuation.
3. Lock the original reference. Record per-family visual fingerprints, distinguishing observed attributes and measured values from estimates. No inherited aesthetic from previous projects unless explicitly requested.

## Routing
- Literal visible assets: extract-assets.
- Low-resolution source reconstruction: extract-assets then rebuild-assets; never claim recovery of hidden pixels.
- New matching assets: expand-assets in family-match or gap-fill mode, anchored to actual source crops; use polish-assets review.
- Complex scene or persistent deformities: divide by asset family (characters, vegetation, architecture, animals, objects), create isolated assets at useful scale, review each, then compose as separate layers. Do not repeatedly regenerate the whole scene to fix one detail. Keep previously approved assets unchanged. Route composition to compose-assets and finishing to polish-assets asset-lock.
- Vector output: trace actual reviewed masks/paths; choose monochrome or color trace according to the asset. Use extract-assets/scripts/trace_alpha.py or trace_colors.py if dependencies exist. Preserve the raster master, actual paths and transparency. Reject forced vectorization when texture is central. Do not call a raster embedded in SVG an editable vector.
- Identity: use extract-taste with approved assets, create-design-md to document, refine-taste to iterate.
- Layout and interface: use existing create-canvas, component-canvas, improve-ui and related skills only when appropriate.
- Composition: use compose-assets scene-lock when an approved full scene exists; retain it as immutable base and repair only specified regions. Asset sheets are secondary masters. Use new-scene composition only when requested or no approved scene exists. Validate contextual color, scale, layout, depth and texture as well as individual pixels; never regenerate the whole approved scene or globally recolor approved assets. Polish with asset-lock by default after approval; source-lock is for preapproval fidelity. Changes to palette, saturation, contrast, temperature or texture require explicit user authorization. Produce editable layers when feasible; do not claim a Figma file unless one exists.

## Quality and delivery
Compare reference, raw and corrected versions at intended size and enlarged. Check medium, color, contours, detail, anatomy, typography, scale and coherence. Mark accepted/revise/reject. User approval is scoped to the actual delivered artifact (e.g. a concept sheet does not imply individual exports or vector approval).
Record actual tools used, dependencies not executed, output paths, rights and limitations. Keep source, extracted, rebuilt, generated and polished masters separate. No publishing third-party or user artwork without authorization. Use only actual available tools; repository access is not software installation. Do not promise perfect replication.
Offer transparent PNG and editable SVG when suitable; package individual assets and manifest if requested. Preserve approved versions; revise only failing elements.

## Validation status
See VALIDATION.md. The workflow is user-validated in supervised pilots; it is not autonomous software and is not globally installed in ChatGPT/Codex by committing this file.
