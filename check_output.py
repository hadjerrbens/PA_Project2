"""
check_output.py - SHARED TOOL (nobody edits it). Run it to see if your part is DONE.

    python check_output.py

It checks the contract between members: output.csv (A -> B) and video_metadata.json (C).
"""
import json
import os

import pandas as pd

from config import COLUMNS, OUTPUT_CSV, PLOTS_DIR, RESULTS_DIR, VIDEO_JSON

ok = True


def check(label, condition, detail=""):
    global ok
    ok &= bool(condition)
    print(f"[{'PASS' if condition else 'FAIL'}] {label} {detail}")


# ---- Member A: output.csv ----
if os.path.isfile(OUTPUT_CSV):
    df = pd.read_csv(OUTPUT_CSV, keep_default_na=False)
    check("A: output.csv has the agreed columns, in order", list(df.columns) == COLUMNS)
    check("A: output.csv has 2055 rows", len(df) == 2055, f"(found {len(df)})")
    check("A: employee_id values are unique", df["employee_id"].is_unique)
    check("A: no empty employee_name / primary_skill",
          (df["employee_name"] != "").all() and (df["primary_skill"] != "").all())
    check("A: years_experience is numeric", pd.api.types.is_numeric_dtype(df["years_experience"]))
else:
    check("A: output.csv exists (run python flatten.py)", False)

# ---- Member B: results and plots ----
for f in ["certifications_by_type.csv", "employees_expired_certs.csv"]:
    check(f"B: results/{f} exists", os.path.isfile(os.path.join(RESULTS_DIR, f)))
n_plots = len([f for f in os.listdir(PLOTS_DIR) if f.endswith(".png")]) if os.path.isdir(PLOTS_DIR) else 0
check("B: at least 1 plot in plots/ (bonus)", n_plots >= 1, f"(found {n_plots})")

# ---- Member C: video metadata ----
if os.path.isfile(VIDEO_JSON):
    meta = json.load(open(VIDEO_JSON, encoding="utf-8"))
    need = ["frame_width", "frame_height", "fps", "total_frames", "duration_seconds", "file_format"]
    check("C: video_metadata.json has all required keys", all(k in meta for k in need))
    if meta.get("fps"):
        check("C: duration = total_frames / fps",
              abs(meta["duration_seconds"] - meta["total_frames"] / meta["fps"]) < 0.05)
else:
    check("C: video_metadata.json exists (run python video_metadata.py)", False)

print("\nALL GOOD" if ok else "\nSome checks failed. Fix your own part (see the FAIL lines).")
