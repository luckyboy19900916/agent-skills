#!/usr/bin/env python3
"""Printability estimate for STL files; this is not a slicer.

Usage: python3 overhang.py MODEL.stl [MODEL2.stl ...]
Reports total area, bed contact, and area facing down more than 45 degrees that is not on the bed.
Supports, print time and material still need a real slicer report. Requires numpy.
"""
import json
import sys

import numpy as np


def triangles(path):
    data = open(path, "rb").read()
    if data[:5] == b"solid" and b"facet" in data[:400]:
        verts = [list(map(float, line.split()[1:4])) for line in data.decode().splitlines() if line.strip().startswith("vertex")]
        return np.array(verts, dtype=np.float64).reshape(-1, 3, 3)
    count = int(np.frombuffer(data[80:84], "<u4")[0])
    records = np.frombuffer(data[84:84 + count * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return records["v"].astype(np.float64)


for path in sys.argv[1:]:
    tri = triangles(path)
    cross = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    length = np.linalg.norm(cross, axis=1)
    area = length / 2
    nz = cross[:, 2] / np.maximum(length, 1e-12)
    zc = tri[:, :, 2].mean(1)
    on_bed = zc < tri[:, :, 2].min() + 0.2
    overhang = (nz < -np.cos(np.radians(45))) & ~on_bed
    print(json.dumps({
        "file": path,
        "area_mm2": round(float(area.sum())),
        "bed_contact_mm2": round(float(area[on_bed & (nz < -0.99)].sum())),
        "overhang_gt45_mm2": round(float(area[overhang].sum())),
        "overhang_pct": round(100 * float(area[overhang].sum() / area.sum()), 2),
        "lowest_overhang_z_mm": round(float(zc[overhang].min()), 2) if overhang.any() else None,
    }, ensure_ascii=False))
