#!/usr/bin/env python3
"""Locate a small crop inside a larger figure page (normalised cross-correlation, FFT).

Usage: locate_crop.py <crop.png> <page.png> [min_scale max_scale]
Prints best NCC and the bounding box in page pixels.
"""
import sys
import numpy as np
from PIL import Image
from scipy.signal import fftconvolve


def ncc_map(page, tmpl):
    """Normalised cross-correlation of tmpl over page (valid region)."""
    t = tmpl - tmpl.mean()
    t2 = (t * t).sum()
    num = fftconvolve(page, t[::-1, ::-1], mode="valid")
    # local sums for normalisation
    ones = np.ones_like(t)
    s = fftconvolve(page, ones[::-1, ::-1], mode="valid")
    s2 = fftconvolve(page * page, ones[::-1, ::-1], mode="valid")
    n = t.size
    den = np.sqrt(np.maximum(t2 * (s2 - s * s / n), 1e-6))
    return num / den


crop = Image.open(sys.argv[1]).convert("L")
page = Image.open(sys.argv[2]).convert("L")
lo = float(sys.argv[3]) if len(sys.argv) > 3 else 0.1
hi = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6

best = (-1, None)
for sc in np.arange(lo, hi, 0.02):
    nw, nh = int(crop.size[0] * sc), int(crop.size[1] * sc)
    if nw < 24 or nh < 24:
        continue
    if nw >= page.size[0] or nh >= page.size[1]:
        continue
    t = np.asarray(crop.resize((nw, nh), Image.BILINEAR)).astype(np.float64)
    p = np.asarray(page).astype(np.float64)
    m = ncc_map(p, t)
    idx = np.unravel_index(np.argmax(m), m.shape)
    v = float(m[idx])
    if v > best[0]:
        best = (v, (round(float(sc), 2), int(idx[1]), int(idx[0]), nw, nh))

v, info = best
print("%s in %s -> NCC %.4f at scale %s, x=%d y=%d (w=%d h=%d)" % (
    sys.argv[1], sys.argv[2], v, info[0], info[1], info[2], info[3], info[4]))
