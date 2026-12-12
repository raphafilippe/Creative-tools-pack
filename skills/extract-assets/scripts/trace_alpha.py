"""Trace a reviewed alpha mask as an editable monochrome SVG.
Requires Pillow, numpy, scikit-image. Does not recover lost detail.
Usage: python trace_alpha.py mask.png output.svg --color '#344338'
"""
import argparse
import re
from pathlib import Path
import numpy as np
from PIL import Image
from skimage.measure import find_contours, approximate_polygon

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mask", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--color", default="#000000")
    p.add_argument("--threshold", type=float, default=0.5)
    p.add_argument("--tolerance", type=float, default=0.18)
    a = p.parse_args()
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", a.color):
        p.error("Color must be #RRGGBB")
    if not 0 < a.threshold < 1 or not 0 <= a.tolerance <= 2:
        p.error("Threshold must be between 0 and 1; tolerance between 0 and 2")
    alpha = np.asarray(Image.open(a.mask).convert("L"), dtype=float) / 255
    h, w = alpha.shape
    paths = []
    for contour in find_contours(np.pad(alpha, 1), a.threshold, fully_connected="high"):
        if len(contour) < 5:
            continue
        contour = approximate_polygon(contour, a.tolerance) - .5
        if len(contour) < 4:
            continue
        paths.append("M" + " L".join(f"{x:.2f},{y:.2f}" for y, x in contour) + " Z")
    if not paths:
        p.error("No contours suitable for tracing")
    d = " ".join(paths)
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<path fill="{a.color}" fill-rule="evenodd" d="{d}"/></svg>', encoding="utf-8")
    print(f"Exported {len(paths)} contour loops at {w}x{h}; review against source.")
if __name__ == "__main__":
    main()
