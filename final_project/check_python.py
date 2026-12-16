"""Run the Python models in scratch space. No raw data or network needed."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

import numpy as np
import pandas as pd
import scipy
import pyproj
import shapefile
from scipy.spatial import cKDTree

base = Path(__file__).resolve().parent
out = base / "output"
for package in (np, pd, scipy, pyproj, shapefile):
    print(package.__name__, package.__version__, flush=True)
for script in base.glob("[01][0-9]_*.py"):
    compile(script.read_text(encoding="utf-8"), str(script), "exec")
xy = pyproj.Transformer.from_crs(4326, 3826, always_xy=True).transform(121.5, 25)
assert np.isfinite(xy).all() and cKDTree([xy]).query(xy)[0] == 0
archive = base.parent / "PBA_2021-2026_data.zip"
if archive.exists():
    with zipfile.ZipFile(archive) as z:
        print("Historical archives:", sum(n.lower().endswith(".zip") for n in z.namelist()))
missing = [f for f in ("mrt_raw.csv", "waste_raw.csv", "addresses_raw.csv")
           if not (out / "raw" / f).is_file()]
if missing:
    print("Optional raw rebuild needs:", ", ".join(missing))
print("Starting M1-M5 and 42 scenarios using the tracked sample.", flush=True)
with tempfile.TemporaryDirectory(prefix="team14-") as tmp:
    target = Path(tmp) / "final_project" / "output"
    target.mkdir(parents=True)
    shutil.copyfile(out/"garbage_sales.csv.gz", target/"garbage_sales.csv.gz")
    for name in ("17_unified.py", "18_equivalents.py"):
        run = subprocess.run([sys.executable, "-X", "utf8", str(base / name)], cwd=tmp,
                             env=dict(os.environ, OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1"),
                             stdout=subprocess.PIPE, encoding="utf-8")
        if run.returncode:
            raise SystemExit(f"{name} failed. See the error above.")
    cols = ["sales", "doors", "adj_R2_log", "cv_RMSE", "cv_MAE"]
    def scores(path):
        return pd.read_csv(path/"unified_models.csv").set_index("model").loc[
            ["M1","M2","M3","M4","M5"], cols]
    models = scores(target)
    np.testing.assert_allclose(models, scores(out), atol=1e-5, rtol=0)
    if (target/"door_folds.txt").read_text().splitlines() != (out/"door_folds.txt").read_text().splitlines():
        raise ValueError("Address partitions differ from the R input.")
    def results(path):
        return pd.read_csv(path).set_index(["model","district","ping"]).sort_index()[
            ["premium_pct","metres","m_lo","m_hi"]]
    estimates = results(target/"equivalents.csv")
    reference = results(base/"report"/"figures"/"estimates_R.csv")
    pd.testing.assert_index_equal(estimates.index, reference.index)
    np.testing.assert_allclose(estimates, reference, atol=.001, rtol=0, equal_nan=True)
    print(models.round(4).to_string())
    print("30 ping (metres):", estimates.loc[("M5","Taipei",30),"metres"])
    print("PYTHON PASS: M1-M5, address folds and 42 price/MRT scenarios match the benchmarks.")
