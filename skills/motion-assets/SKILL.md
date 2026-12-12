---
name: motion-assets
description: Animate approved layouts, illustrations, typography and patterns from their actual source layers while preserving visual identity; export rendered motion and document timeline and technical validation.
---

# Motion Assets v0.1 — supervised motion graphics

## 1. Lock the artwork
Reopen the approved source SVG, layered document or raster assets. Record hashes, dimensions, groups, typography, colors, texture, approval scope and existing compositing order. Do not regenerate approved artwork to create motion. Preserve immutable masters. Distinguish editable vector paths from raster images in an SVG.

## 2. Plan movement
Choose duration, aspect ratio, frame rate, output, reading order, hold and loop behavior. Use a limited motion vocabulary (translation, proportional scale, rotation, mask reveals, opacity and timing) that fits the source's visual language. Keep text legible at target size; avoid gratuitous motion, fake 3D, deformation, global recoloring, contrast or saturation changes. New sound is optional and requires appropriate rights. If a user requests actual character or botanical articulation, use separately rigged parts or reviewed masks; a reveal is not articulated growth.

## 3. Render
Animate actual approved groups with explicit transforms, masks, easing, timing and layer order. Use native SVG/HTML animation, Pillow/CairoSVG with FFmpeg, or a tested motion engine as available. Preserve clipping and texture; avoid stretching. Maintain the fully assembled approved layout during the hold. Temporary opacity and compositing may change displayed color; interpolation and video encoding are not lossless. For a seamless loop, match initial/final states before encoding and inspect the resulting playback boundary; no claim of pixel-perfect decoded frames in lossy video.

## 4. Quality gate
Inspect representative frames and actual exports; check unwanted clipping, legibility, pace, hierarchy, frame count, duration, resolution, color and source identity. Measure fully assembled frame against the approved raster where available, disclose antialiasing differences. Confirm actual container/codec via ffprobe if available. Offer a still or sequence preview, video and reusable timeline/source files; distinguish a script/project from a native After Effects project. Do not claim automatic motion rigging or Figma/AE integration if untested. Keep art files out of public repository without authorization.

## Pilot 001 — Maré / Caderno de Verão
Approved story.svg/story.png and editorial.svg/editorial.png from Expand Layouts were used directly. Story: 1080x1920, 15 animated groups, entrance of glyph outlines, floral mask reveal, stamp translation, sequential support copy and ornament. Editorial: 1600x590, four sequential panel-content wipes. Both eight seconds, 24 fps, 192 frames, H.264 MP4, no audio. Smoothstep entrance, central hold of exact approved PNG before encoding, mirrored exit. Pre-encoding loop endpoint equality verified. Fully assembled layer renders differed from approved PNG by at most 1 channel level for Story and 2 for Editorial (antialiasing/compositing); hold used approved PNG. FFprobe verified video specs; representative Story frames reviewed. H.264 4:2:0 is lossy, playback boundary not tested in external apps. No generative redraw, no color grading. Local project kit with renderer and assets delivered; artistic approval pending. No artwork committed. This is a supervised protocol, not an automated motion engine.
