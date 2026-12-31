#!/usr/bin/env python3
"""Independent check of Blacklight's flagship RNG claim.

Claim (blacklight.science, 2026-12-10): the 15 values plotted in Figure 1 of
PLOS ONE 2026, doi:10.1371/journal.pone.0344573 ("oxygen uptake in a 3000 m time
trial for 15 athletes") are

    VO2 = 3.58 + 0.25 * np.random.randn(15)   with np.random.seed(42)

Source data: Zenodo 10.5281/zenodo.17702665, file "MLSS-Full Data.xlsx"
sha256 5563e24001141846fafda7b7ae9c8d0ba00911da99d804a9f1c3cf6c24017281

This script dumps the workbook and tests the claim numerically.
Run:  PYTHONPATH=./pylibs python3 verify_seed42_plosone.py
"""
import openpyxl, numpy as np, hashlib, json, os

BASE = os.path.dirname(os.path.abspath(__file__))
XLSX = os.path.join(BASE, "MLSS-Full_Data.xlsx")

print("sha256:", hashlib.sha256(open(XLSX, "rb").read()).hexdigest())

wb = openpyxl.load_workbook(XLSX, data_only=True)
print("sheets:", wb.sheetnames)
for ws in wb.worksheets:
    print("\n=== sheet:", ws.title, ws.dimensions)
    for row in ws.iter_rows(min_row=1, max_row=min(ws.max_row, 40), max_col=min(ws.max_column, 14)):
        vals = [c.value for c in row]
        if any(v is not None for v in vals):
            print([str(v)[:22] if v is not None else "" for v in vals])

# Collect every numeric cell
nums = []
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, (int, float)):
                nums.append((ws.title, c.coordinate, float(c.value)))
print("\nnumeric cells:", len(nums))

# Target sequence
np.random.seed(42)
target = 3.58 + 0.25 * np.random.randn(15)
print("target np.random.seed(42) sequence:")
print([round(float(x), 6) for x in target])

# Try to find 15 consecutive values in any column that match
best = None
for ws in wb.worksheets:
    for col in range(1, ws.max_column + 1):
        colvals = []
        for r in range(1, ws.max_row + 1):
            v = ws.cell(row=r, column=col).value
            if isinstance(v, (int, float)):
                colvals.append((r, float(v)))
        for start in range(0, max(0, len(colvals) - 14)):
            seg = [v for _, v in colvals[start:start + 15]]
            diffs = [abs(a - b) for a, b in zip(seg, target)]
            m = max(diffs)
            if best is None or m < best[0]:
                best = (m, ws.title, col, colvals[start][0], seg)

print("\nclosest 15-value run anywhere in workbook:")
print("max abs diff:", best[0], "sheet:", best[1], "col:", best[2], "start row:", best[3])
print([round(x, 6) for x in best[4]])

# Also try to locate the 15 VO2 values by scanning for rounded matches
rounded_target = [round(float(x), 4) for x in target]
hits = [(t, c, v) for (t, c, v) in nums if round(v, 4) in rounded_target]
print("\ncells matching any target value to 4 dp:", len(hits))
for h in hits[:40]:
    print(h)
