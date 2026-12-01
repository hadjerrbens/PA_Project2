"""
config.py - SHARED SETTINGS.
Description: Paths and the agreed column names used by all modules.
"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Inputs
DATA_FILE = os.path.join(BASE_DIR, "data", "employees-10-level_5MB.json")
VIDEO_FILE = os.path.join(BASE_DIR, "data", "Every Physics Law Explained in 11 Minutes.mp4") 

# Outputs (required deliverables live in the project root)
OUTPUT_CSV = os.path.join(BASE_DIR, "output.csv")
VIDEO_JSON = os.path.join(BASE_DIR, "video_metadata.json")

# Extra outputs
RESULTS_DIR = os.path.join(BASE_DIR, "results")   # analysis CSVs
PLOTS_DIR = os.path.join(BASE_DIR, "plots")       # figures 

# The agreed contract between A (writes) and B (reads)
COLUMNS = [
    "employee_id", "employee_name", "email", "city", "state", "country", "timezone",
    "project_id", "project_name", "task_id", "task_description",
    "primary_skill", "secondary_skills", "years_experience", "domains",
    "current_certs", "expired_certs", "certs_verified", "certs_last_updated",
]

# Separator used when a list is stored inside one CSV cell
LIST_SEP = ";"
