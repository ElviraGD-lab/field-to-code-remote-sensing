"""Screening comparison of Sentinel-2 L1C and L2A for one acquisition.

Inputs : one L1C .SAFE folder and the L2A .SAFE folder of the same acquisition
         (see ../data-register.md).
Output : percentiles of the ratio L2A / L1C for B12, B11 and B8A and of the
         difference NBR(L2A) - NBR(L1C), printed to the screen.
Pixels : L2A scene classification 4 (vegetation) and 5 (not vegetated),
         L1C reflectance above 0.02. No terrain model is used.

This is a screening, not a result: it does not separate the atmospheric
correction from the terrain correction.

Usage:
    python screen_l1c_l2a.py <L1C.SAFE> <L2A.SAFE> [x y half]
    x, y  : pixel of the 20 m grid at the centre of a window (optional)
    half  : half size of the window in pixels (optional, default 250)
"""
import glob
import sys

import cv2
import numpy as np

QUANTIFICATION = 10000.0  # digital number per unit of reflectance
OFFSET = -1000.0          # radiometric offset, processing baseline 04.00 and later


def read(pattern):
    """Read one JPEG 2000 band as float."""
    files = glob.glob(pattern)
    if len(files) != 1:
        sys.exit(f"expected one file for {pattern}, found {len(files)}")
    band = cv2.imread(files[0], cv2.IMREAD_UNCHANGED)
    if band is None:
        sys.exit(f"cannot read {files[0]}")
    return band.astype(np.float64)


def reflectance(dn):
    return (dn + OFFSET) / QUANTIFICATION


def percentiles(values, which=(5, 25, 50, 75, 95)):
    return np.round(np.percentile(values, which), 3)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    l1c = sys.argv[1].rstrip("/") + "/GRANULE/*/IMG_DATA/"
    l2a = sys.argv[2].rstrip("/") + "/GRANULE/*/IMG_DATA/R20m/"
    window = None
    if len(sys.argv) >= 5:
        x, y = int(sys.argv[3]), int(sys.argv[4])
        half = int(sys.argv[5]) if len(sys.argv) >= 6 else 250
        window = (slice(y - half, y + half), slice(x - half, x + half))

    scl = read(l2a + "*_SCL_20m.jp2")
    land = np.isin(scl, [4, 5])
    toa, boa = {}, {}
    for name in ("B12", "B11", "B8A"):
        dn_toa = read(l1c + f"*_{name}.jp2")
        dn_boa = read(l2a + f"*_{name}_20m.jp2")
        toa[name], boa[name] = reflectance(dn_toa), reflectance(dn_boa)
        ok = land & (dn_toa > 0) & (dn_boa > 0) & (toa[name] > 0.02)
        print(name, "tile   n =", int(ok.sum()),
              "ratio L2A/L1C p5 p25 p50 p75 p95:",
              percentiles(boa[name][ok] / toa[name][ok]))
        if window:
            okw = ok[window]
            print(name, "window n =", int(okw.sum()),
                  "ratio L2A/L1C p5 p25 p50 p75 p95:",
                  percentiles((boa[name][window] / toa[name][window])[okw]))

    ok = land & (toa["B12"] > 0.02) & (toa["B8A"] > 0.02)
    nbr_toa = (toa["B8A"] - toa["B12"]) / (toa["B8A"] + toa["B12"])
    nbr_boa = (boa["B8A"] - boa["B12"]) / (boa["B8A"] + boa["B12"])
    diff = nbr_boa - nbr_toa
    print("NBR(L2A) - NBR(L1C) tile   p5 p50 p95:", percentiles(diff[ok], (5, 50, 95)))
    if window:
        print("NBR(L2A) - NBR(L1C) window p5 p50 p95:",
              percentiles(diff[window][ok[window]], (5, 50, 95)))


if __name__ == "__main__":
    main()
