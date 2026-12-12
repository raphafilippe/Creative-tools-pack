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
