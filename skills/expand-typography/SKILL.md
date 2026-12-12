---
name: expand-typography
description: Study reference lettering, reconstruct observed glyphs, design original missing glyphs using the same visual grammar, compose words and export true editable vector outlines.
---

# Expand Typography v0.2

## 1. Reference lock
Inspect the actual reference crop at native and enlarged scales. Record source, resolution, visible glyphs, occlusion, rights and uncertainty. Separate observed glyphs from inferred or new designs. Do not treat proprietary lettering as a licensed font. Preserve source art locally; no publication without authorization.

## 2. Letterform fingerprint
Measure or estimate cap height, baseline, width-to-height ratio, stroke contrast, axis, curvature, terminals, counters, joins, ornament logic, optical spacing and diacritics. Distinguish measured values from estimates. Derive rules from the actual reference rather than impose a generic display style.

## 3. Controlled pilot
Create one control word using only observed letters and one new word requiring missing letters. Reconstruct visible outlines via tracing or deliberate Bézier drawing; label approximations. Design missing glyphs using documented structural rules. Prefer true vector paths for geometrical lettering; use image generation only for exploratory concepts or complex manual textures, not as a substitute for usable glyph outlines.

## 4. Polish and compose
Check baseline, cap height, counter openings, stroke consistency, joins, diacritics, word spacing and optical balance. Preserve approved colors and outlines; adjust only defective regions. Use comparable cap heights in reference comparisons. Separate ornamental variants where necessary. Do not claim exact recovery from small raster samples.

## 5. Deliver and validate
Provide editable SVG paths grouped by glyph, transparent raster previews, reference comparison and manifest distinguishing observed/reconstructed/new glyphs. Render the actual SVG for review. Seek visual approval of the small pilot before expanding to full alphabet, digits, punctuation, accented letters or font compilation. Do not call a wordmark an installable typeface. TTF/OTF creation requires original/licensed outlines, character mapping, metrics, spacing, kerning, and testing.

Pilot 001: FARM Rio Coração Carioca lookbook, 296 x 62 px lettering crop. A/R/I/O/C observed; M/E/acute newly designed. MARÉ and RIO drawn as Bézier SVG paths and rendered locally; ornamental sun and palm are reinterpretations. User approval pending. No reference imagery or derived artwork committed. Protocol is supervised, not an automated font generator.

## Font compilation — v0.2 pilot
After user approval of the wordmark pilot, extend original vector geometry into uppercase A–Z, numerals, precomposed Portuguese accents and selected punctuation. Design missing glyphs explicitly and preserve accepted geometry. Map lowercase to uppercase for a display caps prototype; disclose absence of distinct lowercase. Keep decorative variants optional via OpenType ss01 and private-use mappings; avoid mandatory ornaments in accented forms. Normalize contour winding and holes; use cubic outlines for CFF OTF and convert curves to quadratic for TTF. Set cap height, ascender/descender, bearings, advance widths, cmap, name and OS/2 tables; add initial optical kerning. Test both compiled formats by reopening and rendering all mapped nonspace codepoints; check alternate substitution and actual specimen. Provide editable SVGs and reproducible source generator. Do not publish derived font/artwork without authorization or claim commercial licensing. A font generator is not an installed font or a full automated type design pipeline.

Pilot 002: Maré Display Regular experimental prototype; 103 glyphs (including .notdef and space), 153 mapped codepoints, 14 kerning pairs, I/O variants in ss01. Locally compiled TTF and CFF OTF using FontTools; FreeType/Pillow rendered all mapped nonspace characters with nonempty masks in both formats, and ss01 changed RIO rendering. Visual specimen rendered from compiled TTF. User approval pending for newly designed characters; no exhaustive kerning, text shaping, Windows or Figma install test. Colab notebook and SVGs provided as local kit, no binary fonts or artwork committed; generator execution in Colab not verified.
