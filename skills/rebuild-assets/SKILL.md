---
name: rebuild-assets
description: Reconstruct low-resolution extracted graphic assets selectively, retaining original pixels as a reference and producing transparent high-resolution raster variants or editable vector approximations.
---

# Rebuild Assets — experimental v0.1

Use after extract-assets; before extract-taste or expand-assets. Never overwrite literal extracted assets.

1. Inspect source crop, original mask, visible resolution and occlusions. Distinguish enlargement, tracing and interpretive redraw. Keep third-party images local; require appropriate rights for reuse/publication.
2. Select per asset:
   - Flat marks: trace reviewed alpha contours, preserving holes and corners. Compare against source; reject excessive smoothing or missing strokes.
   - Multicolor illustration: quantize actual foreground colors in Lab and trace color regions, preserving silhouette, visual details and original raster. Start with 16–32 colors; compare across variants. Export paths as SVG. Reject posterization if texture or line detail is essential.
   - Textured art and photos: prefer alpha-aware raster resampling (premultiplied alpha, Lanczos). Report original and output dimensions. Upscaling is not detail recovery.
   - Skewed print: optionally rectify perspective with reviewed corner coordinates; never crop off perforations, borders, or lettering. Preserve unrectified PNG.
   - Missing or illegible details: request higher-resolution source; if user wants interpretive redraw, label all invented details. Do not claim identical assets.
3. Provide separate files for original extracted PNG, enlarged PNG, reconstructed SVG (if appropriate), rendered SVG preview and source crop. Keep metadata for provenance, actual method/backend, original dimensions, output dimensions and known differences.
4. Compare at original size and enlarged on contrasting backgrounds. Review edges, texture, colors, fine linework, typography, silhouette and transparency. Mark accepted, partial, or rejected per asset. Never present a failed variant as approved.
5. Do not call external model APIs or publish third-party artwork without user permission. If SAM2, rembg, VTracer or super-resolution models are unavailable, disclose that and use the reviewed local fallback.

Pilot 03: local OpenCV Lab quantization and scikit-image contours demonstrated a multicolor vector approximation. Lanczos produced 1200px raster variants but did not recover source details. Spline smoothing lost ornament rays; reject this approach for that asset. No SAM2, rembg, VTracer or generative reconstruction executed.
