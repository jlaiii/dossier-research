#!/usr/bin/env python3
"""Multi-scale, shift-tolerant NCC between two figure panels.

Used to test the /duped/ across-paper claim:
  2025.PMC12472720.fig10 (Pharmaceuticals, MDPI) 10A/10B
  vs 2022.PMC9019931.fig4 (BMC Complement Med Ther) 4C "SC".
"""
import numpy as np
from PIL import Image
import sys, json


def prep(path, box=None):
    im = Image.open(path).convert("L")
    if box:
        im = im.crop(box)
    return im


def ncc(a, b):
    a = a - a.mean()
    b = b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d else 0.0


def match(A, B, win_frac=0.55):
    a = np.asarray(A).astype(np.float32)
    bh, bw = B.size[1], B.size[0]
    # central window of A
    wh, ww = int(a.shape[0] * win_frac), int(a.shape[1] * win_frac)
    y0 = (a.shape[0] - wh) // 2
    x0 = (a.shape[1] - ww) // 2
    win = a[y0:y0 + wh, x0:x0 + ww]
    best = (-1, None)
    for scale in np.arange(0.55, 1.35, 0.05):
        nw, nh = max(8, int(bw * scale)), max(8, int(bh * scale))
        b = np.asarray(B.resize((nw, nh), Image.BILINEAR)).astype(np.float32)
        if nw <= ww + 2 or nh <= wh + 2:
            continue
        step = max(1, (nw - ww) // 12)
        for yy in range(0, nh - wh, step):
            for xx in range(0, nw - ww, step):
                sub = b[yy:yy + wh, xx:xx + ww]
                v = ncc(win, sub)
                if v > best[0]:
                    best = (v, (round(float(scale), 2), yy, xx))
    return best


if __name__ == "__main__":
    mdpi = prep(sys.argv[1])
    bmc = prep(sys.argv[2])
    print(sys.argv[1], mdpi.size, "vs", sys.argv[2], bmc.size)
    v, p = match(mdpi, bmc)
    print("best NCC %.4f at scale/offset %s" % (v, p))
