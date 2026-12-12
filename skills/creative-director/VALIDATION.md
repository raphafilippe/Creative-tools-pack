# Creative Tools Pack — supervised validation log

## Pilot A — FARM Rio lookbook (Ana Gerundo and collaborators)
Reference: https://anagerundo.com/LOOKBOOK-FARM-RIO-design-grafico-2

- Initial extract-taste: generic geometry did not meet the user's expectation of reusable real assets.
- Extract assets: user positively evaluated the first mask-based extraction. Some contours and small details remained limited by source resolution.
- Rebuild: multicolor trace was promising; enlarged source did not gain original information. Smoothed ornament was rejected.
- Expand v1: concept approved, aesthetic too reminiscent of AI and too heavily engraved/aged.
- Expand v2: user explicitly approved improved fidelity. Reference-locked photographic botanical collage, restrained texture, muted color, simpler graphic marks.
- Polish pass: exercised on the approved sheet; no independent claim of full artifact removal.
- SVG pack: user explicitly confirmed successful use. Prior output contained editable paths and retained raster versions; texture loss and path complexity remain tradeoffs.

## Pilot B — Casa Natureza, FARM Rio
Reference: https://www.behance.net/gallery/257010749/Estampa-Casa-Natureza-Colecao-Verao-27-FARM-Rio
Scope: first illustration only, no clothing or videos.

- Text-only exploratory generation did not match visual reference.
- After user supplied the actual image, reference-anchored vertical illustration was strongly approved aesthetically; small figures and animals retained deformation.
- Full-scene polish did not resolve all deformations. User identified scene complexity as a limiting factor.
- Modular sheet of people, animals, vegetation, architecture and garden objects was explicitly approved. This validates the sheet's visual concept, not individual alpha masks or vector exports for this reference.
- Generalizable lesson: use actual visual anchor, keep style specific to the current reference, generate complex assets separately and compose later.

## Reusable implementation
trace_colors.py is a newly consolidated local fallback (OpenCV Lab quantization and scikit-image contours). Tested on pilot A transparent floral PNG: 469 × 562, 32 palette colors, valid render, 34 SVG path elements, no embedded image, alpha 0–255. Output approximately 4.1 MB, many subpaths; not an optimized export. Visual inspection showed some residual pale interior areas inherited from the mask. Preserve raster master and review mask; no claim of identical pixels or recovered texture. This is a reusable implementation of the approach, not the exact historical pilot script.

## Remaining work
SAM2, rembg and VTracer integration not executed in these pilots. Automatic segmentation, image generation, asset orchestration, Figma export and layout composition are not bundled automation. No source or generated artwork is committed. Approval refers to user feedback in the supervised sessions, not benchmark scores.

## Pilot B continuation — Scene Lock
- Full-scene assembly from isolated assets was rejected by the user for loose integration, different composition and contextual color drift. RGB preservation in isolated crops was insufficient.
- Scene-lock test used the user-supplied approved 1086 × 1448 RGBA master and a previously generated dog asset. Whole-dog replacement with localized OpenCV inpainting changed 7,509 pixels inside a 7,512-pixel mask, zero outside. Enlarged review showed unnaturally smooth exposed vegetation; not recommended as default.
- Selective facial patch instead used an actual crop of the approved dog asset, proportional Lanczos resampling and feathered alpha, without background reconstruction or global color adjustment. Exactly 674 of 1,572,528 pixels changed; zero outside the 682-pixel support mask. Original scene, body and surrounding vegetation were retained. The two-layer ORA and PNG were produced locally. Low resolution remains a constraint. Technical preservation gate passed; user visual approval pending. No artwork committed.
- Rule: prefer the smallest viable correction mask; compare enlarged and at scene scale; do not replace an entire asset when an internal detail can be repaired without exposing hidden background. Reject inpainting seams or loss of contextual texture even if the outside-mask equality gate passes.

## Pilot B continuation — Compose v0.3 new-scene
User clarified that Compose Assets must create a new scene using the actual approved assets, not repair the previous scene. A new outdoor garden composition was built at 1500 x 1120 with cultivation, greenhouse, arch and picnic zones, 35 distinct source files and 95 raster layers including new procedural textured backdrop. Source hashes were checked; no source RGB adjustments applied. A red-tree alpha mask was cleaned to remove a neighboring fragment; master unchanged. Resampling/occlusion and alpha blending alter displayed pixels. OpenRaster archive passed integrity check; reconstructing layers matched exported PNG exactly. Artistic limitations: visible cutout character and new backdrop do not fully reproduce the organic handmade integration of the Expand scene; visual user approval pending. No images committed. Scene-lock remains auxiliary for local repairs.
