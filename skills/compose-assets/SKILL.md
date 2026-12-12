---
name: compose-assets
description: Assemble approved graphical assets into layered compositions without regenerating or recoloring them. Use immutable masters, geometry and normal alpha compositing; route finishing to polish-assets asset-lock.
---

# Compose Assets v0.1

1. Lock approved asset master files and source sheet; record SHA-256, dimensions, color profile and approval scope. If a sheet is approved but individual assets are not yet isolated, use extract-assets masks and review boundaries; preserve source RGB, transparency and artwork. Never assume sheet approval guarantees mask quality.
2. Plan canvas, background, hierarchy, depth, scale, cropping and placement. Use the original reference for layout only if an approved palette exists. Sample colors for new background from approved assets or approved composition. Keep backgrounds on separate layers.
3. Assemble with actual files, not whole-scene image generation. Use translation, proportional scale, rotation if needed, z-order and clipping masks only; preserve normal alpha-over and source color space. No global recoloring, gradients applied over assets, contrast/saturation changes, opacity changes or style transfer. Resampling changes interpolated pixels; keep native masters.
4. Use layer IDs, transforms and stack order in a manifest. Reuse only approved asset files, distinguish new elements, background and repeated instances. If assets overlap on a sheet, do not claim a clean extraction where the source is incomplete.
5. Finish with polish-assets asset-lock. Correct only isolated defects; if regeneration is needed, regenerate a single asset and seek approval before substitution. Validate source-crop RGB on retained pixels, inspect placement/edges at full size and report measured verification separately from visual judgments.
6. Deliver rendered PNG plus layered editable artifact (e.g. OpenRaster, or an HTML/SVG layout containing individually movable raster assets); label raster layers accurately, not vector paths. Provide manifest and assets when requested. No source or artwork uploads to public repos without authorization.

Status: supervised workflow. No claim of fully automated layout or lossless pixels after geometric interpolation.
