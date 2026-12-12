---
name: expand-patterns
description: Build seamless repeat patterns (rapports) from approved graphical asset libraries or newly designed motifs, preserving visual attributes and validating periodic continuity.
---

# Expand Patterns v0.1 — supervised pilot

## 1. Lock and plan
Inspect actual approved source motifs and record hashes, dimensions, alpha, rights and approval scope. Select suitable motifs; no need to force every asset into a pattern. Use the approved visual grammar, including palette, texture, relative scale, density, rhythm and negative space. Keep masters unchanged. New backgrounds and motifs are separate and disclosed.

## 2. Choose repeat
Start with straight repeat on an explicit W × H tile. For tossed arrangements, deliberately vary motif scale, rotation and grouping while balancing negative space and avoiding visibly repetitive rows. Half-drop, brick, mirror and directional repeats are optional future modes, not validated by the first pilot. Design two density options when useful. Do not regenerate approved artwork, apply global filters or recolor without explicit approval.

## 3. Construct periodic geometry
Place actual assets with explicit x/y, dimensions, rotation and z-order. Every instance crossing an edge must appear at the corresponding opposite edge, including corners. Preserve normal alpha compositing; render a master tile and an independently rendered multi-tile region from the same periodic placements. Use enough wrapped instances for oversized or rotated artwork. Document transforms and any mask edits. Preserve original master resolution; resampling is not lossless.

## 4. Validate
Compare repeated tiles pixel-for-pixel with independently rendered periodic region. Check seams visually, rhythm, unwanted directional repetition, tangencies, clipped motifs, white halos and color relationships. Verify source hashes, output dimensions and actual SVG render where provided. Technical continuity does not imply artistic approval. For print, check effective resolution at intended physical repeat size, substrate and color profile; no claim of print readiness without those requirements.

## 5. Deliver
Provide repeat tile PNG, multi-tile preview, manifest with motif IDs and transforms, and editable composition when suitable. SVG with embedded raster motifs is an editable arrangement, not true vector artwork. Use actual SVG outlines only for vector assets, and preserve raster masters. Do not publish source or generated art without authorization. Label reference-derived and new artwork separately.

Pilot 001: Casa Natureza approved botanical library; two straight-repeat arrangements on a new cream ground, 720 × 720 px each, nine unique raster assets each, 12 and 16 motif instances respectively. Both 1440 × 1440 repeated PNGs matched independently rendered periodic regions exactly (2,073,600 pixels each). Source hashes verified, no recoloring, both SVG layouts rendered successfully with CairoSVG; SVG interpolation may differ from PNG. Visual approval pending; Figma import and physical printing not tested. No imagery committed. Workflow protocol, not automatic pattern generator.
