#!/usr/bin/env python3
"""Independent check of a /duped/ image-duplication claim.

Target: Cell Death & Disease 2018, doi:10.1038/s41419-018-0990-2, Fig. 3d
(hiNSC#2 vs hiNSC#3 GLUTA panels).  /duped/ entry id: 2018.PMC6141489.fig3d
(within-paper dup, similarity r=0.986, "cross verified by audit.science 2026.12.18").

We cut the four GLUTA tiles out of the publisher's own figure PNG and look for
evidence that two tiles show the same field (best-shift normalised correlation).

Run: PYTHONPATH=./pylibs python3 verify_fig3d_dupe.py
"""
import numpy as np
from PIL import Image
import os, json

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
FIG = os.path.join(ROOT, "papers", "CDD2018_Fig3.png")
OUT = os.path.join(ROOT, "screenshots")

im = Image.open(FIG).convert("RGB")
a = np.asarray(im).astype(np.float32)
H, W, _ = a.shape
print("figure size", W, H)

# --- find panel d GLUTA row: crops were located visually at y ~2050-2260 ----------
band = a[2050:2350]
# locate tile columns: columns that are almost entirely white (gutter)
gray = band.mean(axis=2)
colwhite = (gray > 245).mean(axis=0)
nonwhite_cols = np.where(colwhite < 0.9)[0]
# group contiguous runs
runs, start = [], nonwhite_cols[0]
prev = nonwhite_cols[0]
for c in nonwhite_cols[1:]:
    if c - prev > 3:
        runs.append((start, prev))
        start = c
    prev = c
runs.append((start, prev))
runs = [r for r in runs if r[1] - r[0] > 80]
print("column runs:", runs)

# rows: find the GLUTA row band (first row of panel d) by row-wise whiteness
rowwhite = (gray > 245).mean(axis=1)
rows = np.where(rowwhite < 0.85)[0]
rr, s, p = [], rows[0], rows[0]
for r in rows[1:]:
    if r - p > 3:
        rr.append((s, p)); s = r
    p = r
rr.append((s, p))
rr = [r for r in rr if r[1] - r[0] > 40]
print("row runs:", rr)

tiles = []
if len(runs) >= 4 and len(rr) >= 1:
    y0, y1 = rr[0]
    for i, (x0, x1) in enumerate(runs[:4]):
        tile = band[y0:y1, x0:x1]
        tiles.append(tile)
        Image.fromarray(tile.astype(np.uint8)).save(os.path.join(OUT, "cdd_fig3d_tile%d.png" % (i + 1)))
    print("saved", len(tiles), "tiles", [t.shape[:2] for t in tiles])


def ncc(a, b):
    a = a - a.mean(); b = b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d else 0.0


def best_shift(t1, t2, maxshift=40):
    """Slide the central window of t1 over t2 at integer offsets; return best NCC."""
    g1 = t1.mean(axis=2); g2 = t2.mean(axis=2)
    h = min(g1.shape[0], g2.shape[0]); w = min(g1.shape[1], g2.shape[1])
    # use a window from t1 smaller than both tiles so every shift is valid
    m = maxshift
    win = g1[m:h - m, m:w - m]
    best = (-1, 0, 0)
    for dy in range(-m, m + 1, 2):
        for dx in range(-m, m + 1, 2):
            sub = g2[m + dy:h - m + dy, m + dx:w - m + dx]
            v = ncc(win, sub)
            if v > best[0]:
                best = (v, dy, dx)
    return best


if len(tiles) == 4:
    res = {}
    for i in range(4):
        for j in range(i + 1, 4):
            v, dy, dx = best_shift(tiles[i], tiles[j])
            res["%d-%d" % (i + 1, j + 1)] = {"ncc": round(v, 4), "dy": dy, "dx": dx}
            print("tile %d vs %d: best NCC %.4f at dy=%d dx=%d" % (i + 1, j + 1, v, dy, dx))
    json.dump(res, open(os.path.join(BASE, "fig3d_ncc.json"), "w"), indent=1)
