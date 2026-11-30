# Code

Scripts that recompute the numbers published in the book and in `../results/`.

- One script per result. The script name, its inputs (as listed in `../data-register.md`) and its output file are written at the top of the script.
- A script reads the original products and writes only to `../results/`.
- Work done by hand in SNAP or QGIS is repeated here by a script, as an independent second computation. If the two disagree, the difference is reported in `../decisions.md` before anything is published.

| Script | What it computes | Status |
|---|---|---|
| `screen_l1c_l2a.py` | Screening comparison of L1C and L2A reflectance and NBR for one acquisition, over vegetation and bare-soil pixels of the whole tile | exploratory, see `../decisions.md`, 29 November 2026 |

Requirements for `screen_l1c_l2a.py`: Python 3 with `numpy`, `rasterio` and the JPEG 2000 driver of GDAL (conda-forge package `libgdal-jp2openjpeg`).

Run on our computer:

```bash
conda run -n python_remote_sensing python screen_l1c_l2a.py <L1C.SAFE> <L2A.SAFE> 4423 4903 250
```
