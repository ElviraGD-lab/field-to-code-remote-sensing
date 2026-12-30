"""Flight days of the sheets of the third laser coverage, read from the GPS time of the points.

For every LAZ sheet: the points are counted by day (UTC). The files use adjusted standard GPS
time (LAS 1.4): seconds since 6 January 1980 minus 1e9; 18 leap seconds are subtracted to get UTC.

Input (data-register.md): the folder with the 102 sheets PNOA_2024_AST_<x>-<y>_H29_NPC01.LAZ.
Output: ../results/third_coverage_flight_days.csv

Run with a Python that has laspy with a LAZ backend and numpy:
python third_coverage_flight_days.py <folder with the LAZ sheets>
"""
import collections
import csv
import datetime
import glob
import os
import pathlib
import sys

import laspy
import numpy as np

RES = pathlib.Path(__file__).resolve().parent.parent / "results"
EPOCH = datetime.date(1980, 1, 6)
LEAP_SECONDS = 18


def main(folder):
    rows, total = [], collections.Counter()
    for path in sorted(glob.glob(os.path.join(folder, "*.LAZ"))):
        days = collections.Counter()
        with laspy.open(path) as reader:
            if reader.header.global_encoding.gps_time_type.value != 1:
                sys.exit(f"{path}: GPS time is not adjusted standard GPS time")
            for chunk in reader.chunk_iterator(5_000_000):
                t = np.asarray(chunk.gps_time) + 1e9 - LEAP_SECONDS
                d, n = np.unique(np.floor(t / 86400).astype(np.int64), return_counts=True)
                for a, b in zip(d, n):
                    days[int(a)] += int(b)
        points = sum(days.values())
        for d, n in sorted(days.items()):
            day = (EPOCH + datetime.timedelta(days=d)).isoformat()
            rows.append((os.path.basename(path), day, n, f"{100 * n / points:.1f}"))
            total[day] += n
    for day, n in sorted(total.items()):
        rows.append(("all sheets", day, n, f"{100 * n / sum(total.values()):.1f}"))
    with open(RES / "third_coverage_flight_days.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sheet", "day_utc", "points", "percent_of_sheet"])
        w.writerows(rows)
    print(len(rows), "rows")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
