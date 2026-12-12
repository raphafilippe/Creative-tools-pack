"""Extract visible pixels using a reviewed grayscale mask; optional monochrome vector."""
import argparse
import re
from pathlib import Path

import cv2
import numpy as np
from PIL import Image


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("image", type=Path)
    p.add_argument("mask", type=Path, help="Full-size grayscale alpha mask: white=keep")
    p.add_argument("output", type=Path)
    p.add_argument("--bbox", nargs=4, type=int, metavar=("X0", "Y0", "X1", "Y1"))
    p.add_argument("--svg-color", help="Optional silhouette color, #RRGGBB")
    a = p.parse_args()
    src = Image.open(a.image).convert("RGBA")
    mask = Image.open(a.mask).convert("L")
    if src.size != mask.size:
        p.error("Image and mask sizes must match")
    if a.bbox:
        x0, y0, x1, y1 = a.bbox
        if not (0 <= x0 < x1 <= src.width and 0 <= y0 < y1 <= src.height):
            p.error("Invalid bounding box")
        src, mask = src.crop(a.bbox), mask.crop(a.bbox)
    if a.svg_color and not re.fullmatch(r"#[0-9a-fA-F]{6}", a.svg_color):
        p.error("SVG color must be #RRGGBB")
    alpha = np.minimum(np.asarray(src.getchannel("A")), np.asarray(mask))
    if not alpha.any():
        p.error("Empty mask")
    a.output.mkdir(parents=True, exist_ok=True)
    src.save(a.output / "source-crop.png")
    Image.fromarray(alpha).save(a.output / "mask.png")
    out = src.copy()
    out.putalpha(Image.fromarray(alpha))
    out.save(a.output / "asset.png")
    if a.svg_color:
        binary = (alpha >= 128).astype(np.uint8) * 255
        contours, _ = cv2.findContours(binary, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
        paths = []
        for c in contours:
            pts = c.reshape(-1, 2)
            if len(pts) < 3:
                continue
            paths.append("M " + " L ".join(f"{x} {y}" for x, y in pts) + " Z")
        if paths:
            w, h = out.size
            d = " ".join(paths)
            (a.output / "silhouette.svg").write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'
                f'<path fill="{a.svg_color}" fill-rule="evenodd" d="{d}"/></svg>',
                encoding="utf-8",
            )
        else:
            print("No contour suitable for SVG; PNG preserved.")
    print(f"Exported {out.width}x{out.height}; nonzero alpha pixels={int(np.count_nonzero(alpha))}")


if __name__ == "__main__":
    main()
