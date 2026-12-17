"""Recompute shared results in isolation. Never write to the archived grid files."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import pandas as pd

project = Path(__file__).resolve().parents[2]
housing = Path("report/housing")
output = Path("output")
comparisons = ["models", "gains", "tests", "contrasts", "coverage"]
benchmarks = ["models", "tests", "effects", "gains", "folds", "mrt_district", "residuals"]
with tempfile.TemporaryDirectory() as root:
    target = Path(root) / "final_project"
    for rel in [housing/"compare.py", Path("17_unified.py"),
                output/"garbage_sales.csv.gz", output/"door_folds.txt"]:
        (target/rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(project/rel, target/rel)
    for rel in [housing/"compare.py", Path("17_unified.py")]:
        subprocess.run([sys.executable, str(target/rel)], cwd=root, check=True,
                       env=dict(os.environ, OPENBLAS_NUM_THREADS="1"))
    assert (project/output/"door_folds.txt").read_text().splitlines() == (target/output/"door_folds.txt").read_text().splitlines()
    for rel in ([housing/(x+".csv") for x in comparisons] +
                [output/("unified_"+x+".csv") for x in benchmarks]):
        expected = pd.read_csv(project/rel)
        if "model" in expected:
            expected = expected[expected.model != "grid250"].reset_index(drop=True)
        actual = pd.read_csv(target/rel)
        pd.testing.assert_frame_equal(actual, expected, check_dtype=False, rtol=1e-6, atol=1e-7)
        print("PASS", rel, len(actual))
    print("Archived grid250 rows excluded. Original output files unchanged.")
