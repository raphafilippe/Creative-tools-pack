---
name: motion-assets
description: Animate extracted or expanded approved graphical assets into independent transparent video overlays for audiovisual editing. Use parameterized motion presets, preserve visual identity and distinguish transform simulations from articulated animation.
---

# Motion Assets v0.2 — Asset Animation

The primary output is individual animated illustrations, ornaments, characters, animals, patterns and graphics for creators' video timelines, not finished social-media videos. Exclude typography, lettering, captions, lower thirds and titles unless explicitly requested. Retain v0.1 layout animation as a historical pilot, not the default.

## 1. Lock and analyze
Reopen actual approved PNG/SVG/layered assets from extract-assets or expand-assets. Record hashes, dimensions, transparency, palette, texture, original silhouette and approval scope. Never regenerate or globally recolor approved artwork. Choose a motion compatible with the asset's structure; separate parts or rig when required. Do not claim a mask reveal is true growth or a scale pulse is anatomical breathing.

## 2. Motion pool
Use deterministic normalized time, duration, fps, intensity, pivot, direction, easing, motion bounds and repeat behavior. Choose a preset or a deliberate sequence. Catalog families: entrance/exit, idle, organic, character/animal, handcrafted, draw/reveal, deformation, physics, graphic accents, depth/perspective, pattern, video interaction. The first implemented engine supports sway, float, breathing (scale simulation), rotation, pop, reveal, stop-motion (stepped transforms), stamp, wind (horizontal bending), bloom-reveal (mask simulation). Do not describe unimplemented family members as available. Preset chaining, true petal/leaf articulation, wing/tail/limb rigging, tracking and audio reaction are future work.

## 3. Motion lock and implementation
Use actual immutable source layers. Maintain source color and texture, proportional scale unless deformation is explicitly intended, and transparent composition. Avoid clipping and accidental halos; use premultiplied alpha when resampling. Render with Codex/Remotion when available, or a documented local fallback. Check installation/runtime access before claiming use. No source imagery in the public repository without authorization. Engine source is in engine/; the local project kit contains the approved sample PNGs and renderer.

## 4. Export
Default: individual MOV ProRes 4444 with real alpha, MP4 with neutral background for review. PNG sequences or alpha WebM on request. Set frame dimensions and duration for intended use; distinguish export resolution from native illustration resolution. Verify ffprobe codec/profile/pixel format/frame count and decode representative frames to confirm nonempty alpha with transparent pixels. Inspect motion at full size and playback boundary. Lossy codec/resampling may alter displayed pixels; no guarantee of exact color in an editor. Document verified vs untested.

## 5. Validation
Pilot v0.1: Maré layout motion was approved as a first version; new direction excludes lettering and finished layouts. Pilot v0.2: Node.js motion-state engine with 10 presets passed normalized endpoint and numeric range tests. Eight samples rendered from approved Casa Natureza and Maré PNGs using local OpenCV/Pillow/FFmpeg fallback; 640 × 640, 24 fps, 77 frames (~3.208s), ProRes 4444 alpha; decoded sample alpha range 0–255 for all eight. Separate MP4 previews. Source SHA-256 recorded. No global color adjustments. Plant bend, floral reveal, animal pulse and sway are transform approximations, not rigs. Remotion adapter prepared but npm registry unavailable in the test environment; Remotion/Codex execution and external editor import untested. User visual approval pending. No artwork committed.
