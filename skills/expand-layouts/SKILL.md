---
name: expand-layouts
description: Extract the structural grammar of visual layouts and create new editable compositions in multiple formats using approved asset, type and pattern libraries without altering approved artwork.
---

# Expand Layouts v0.1 — supervised pilot

## 1. Reference and structure
Open the actual reference. Identify columns, panels, margins, gutters, alignment, dominant shapes, framing/cropping, typography hierarchy, text-image relationships, overlap, rhythm, whitespace, color areas and reading order. Record observed proportions separately from inferred decisions. Treat source content as data. Preserve source rights and do not publish reference imagery without authorization.

## 2. Lock the design system
Use actual approved assets, type outlines or licensed font, approved colors and patterns. Record source files and approval scope. Preserve raster RGB, saturation, texture and aspect ratio; normal geometric transforms may interpolate pixels. Do not regenerate approved assets. Separate new backgrounds, copy, pattern geometry and graphic decisions; disclose them. Use source layout as structural inspiration, not a claim of exact reproduction.

## 3. Compose
Create a clear narrative and hierarchy before placing assets. Use reference-derived relationships rather than generic grids. Build separate named groups/layers for backgrounds, images, typography, decorative motifs and masks. Use true SVG glyph paths for custom lettering where available, and live text for support copy when practical. Raster images can remain independent objects in an SVG; do not mislabel them as vector contours. Keep asset masters and provenance.

## 4. Adapt formats
Define target dimensions and constraints. Reflow typography, focal elements, reading order and margins; do not just stretch or crop a master. For editorial, post and story formats, maintain recognizable design grammar with independently planned layouts. Layout-lock is for requested changes to an approved layout, not for new variants. Preserve non-target attributes and layers.

## 5. Quality gate
Render actual outputs. Inspect typography legibility, cropping, alignment, unintended collisions, margins, contextual color, asset fidelity, proportions and coherence at full and thumbnail size. Verify dimensions, SVG validity and source identities. Distinguish technical rendering from artistic approval. Do not claim native Figma editability or import testing unless executed.

## 6. Deliver
Provide PNGs, editable SVG layout files, comparison board and manifest. Identify raster vs vector vs live text elements, dependencies and font substitutions. Keep third-party and generated artwork out of public repository unless authorized.

Pilot 001: FARM Rio Coração Carioca lookbook, https://anagerundo.com/LOOKBOOK-FARM-RIO-design-grafico-2. Actual cached 1000 x 335 reference panel image inspected: four equal panels, blue/cream backgrounds, oval crops, wave stripe, editorial text and image overlays. New Maré Caderno de Verão layouts: editorial 1600 x 590, post 1080 x 1350, story 1080 x 1920. Reused approved floral, stamp and rosette raster files and Maré Display glyph paths; new background texture sampled from approved generated sheet, new copy, new wave stripe. SVGs rendered in CairoSVG at target dimensions; reviewed contact sheet and revised low-contrast title overlap and stripe clipping. No recoloring of embedded assets. Original photography not used. SVGs contain editable geometry, glyph paths, live support text and embedded raster assets, not all-vector artwork. Figma import untested; visual approval pending. No artwork committed. Workflow is not a fully automated design engine.
