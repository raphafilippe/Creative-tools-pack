"""Approximate a reviewed transparent PNG with editable flat-color SVG paths."""
import argparse
from pathlib import Path
import cv2
import numpy as np
from PIL import Image
from skimage.measure import find_contours, approximate_polygon


def path(mask, tolerance):
    parts = []
    for loop in find_contours(np.pad(mask.astype(float), 1), .5, fully_connected='high'):
        loop = approximate_polygon(loop, tolerance) - .5
        if len(loop) >= 4:
            parts.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for y, x in loop) + ' Z')
    return ' '.join(parts)


def trace(source, output, colors=32, tolerance=.12):
    rgba = np.asarray(Image.open(source).convert('RGBA'))
    h, w = rgba.shape[:2]
    alpha = rgba[:, :, 3] / 255.0
    solid = alpha >= .5
    if not solid.any():
        raise ValueError('Empty foreground')
    if solid.all():
        raise ValueError('Input must contain a reviewed transparent background; isolate first')
    lab = cv2.cvtColor(rgba[:, :, :3].copy(), cv2.COLOR_RGB2LAB)
    data = lab[solid].astype(np.float32)
    k = min(colors, len(data), len(np.unique(data, axis=0)))
    cv2.setRNGSeed(7)
    _, labels, centers = cv2.kmeans(data, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 60, .1), 1, cv2.KMEANS_PP_CENTERS)
    rgb = cv2.cvtColor(np.uint8(np.clip(centers.round(), 0, 255))[None, :, :], cv2.COLOR_LAB2RGB)[0]
    ids = np.full((h, w), -1, dtype=np.int32)
    ids[solid] = labels.ravel()
    order = np.argsort(-np.bincount(labels.ravel(), minlength=k))
    outline = path(alpha, tolerance)
    if not outline:
        raise ValueError('No usable silhouette')
    def fill(i):
        return '#' + ''.join(f'{v:02x}' for v in rgb[i])
    # Dominant-color underlay prevents transparent seams; clip all colors to silhouette.
    body = [f'<defs><clipPath id="silhouette"><path d="{outline}" clip-rule="evenodd"/></clipPath></defs>', f'<g clip-path="url(#silhouette)"><path d="{outline}" fill="{fill(order[0])}" fill-rule="evenodd"/>']
    for i in order:
        d = path(ids == i, tolerance)
        if d:
            body.append(f'<path d="{d}" fill="{fill(i)}" fill-rule="evenodd"/>')
    body.append('</g>')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + ''.join(body) + '</svg>', encoding='utf-8')
    print(f'{w}x{h}; {k} palette colors; {output.stat().st_size} bytes. Review rendered output; texture and soft alpha are approximated.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--colors', type=int, default=32)
    p.add_argument('--tolerance', type=float, default=.12)
    a = p.parse_args()
    if not 1 <= a.colors <= 128 or not 0 <= a.tolerance <= 2:
        p.error('colors must be 1–128 and tolerance 0–2 pixels')
    trace(a.source, a.output, a.colors, a.tolerance)
