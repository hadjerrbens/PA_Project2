"""
config.py - SHARED SETTINGS. NOBODY EDITS THIS FILE ALONE.
If you need a change, tell the team first (it affects everyone).

Student(s): <names>
Project: Project 2 - Data Types Manipulation
Description: Paths and the agreed column names used by all modules.
AI-generated code: <X>%. We confirm that we understand all the code.
"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Inputs
DATA_FILE = os.path.join(BASE_DIR, "data", "employees-10-level_5MB.json")
VIDEO_FILE = os.path.join(BASE_DIR, "data", "sample_video.mp4")  # replace with your own video

# Outputs (required deliverables live in the project root)
OUTPUT_CSV = os.path.join(BASE_DIR, "output.csv")
VIDEO_JSON = os.path.join(BASE_DIR, "video_metadata.json")

# Extra outputs
RESULTS_DIR = os.path.join(BASE_DIR, "results")   # analysis CSVs (Member B)
PLOTS_DIR = os.path.join(BASE_DIR, "plots")       # figures (Member B)

# The agreed contract between A (writes) and B (reads)
COLUMNS = [
    "employee_id", "employee_name", "email", "city", "state", "country", "timezone",
    "project_id", "project_name", "task_id", "task_description",
    "primary_skill", "secondary_skills", "years_experience", "domains",
    "current_certs", "expired_certs", "certs_verified", "certs_last_updated",
]

# Separator used when a list is stored inside one CSV cell
LIST_SEP = ";"
