"""
analysis.py - MEMBER B owns this file.

Student(s): <names>
Project: Project 2, Part A steps 4-5: analysis tasks and visualization
Description: <write 1-2 lines about what this module does>
AI-generated code: <X>%. We confirm that we understand all the code.
"""
import os

import matplotlib
matplotlib.use("Agg")  # save figures to files without opening a window
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from config import LIST_SEP, OUTPUT_CSV, PLOTS_DIR, RESULTS_DIR


def load_table(path=OUTPUT_CSV):
    """
    TODO: read output.csv (written by Member A) into a DataFrame and return it.
    Hint: pd.read_csv(path, keep_default_na=False) keeps empty cells as "" instead of NaN.
    """
    raise NotImplementedError("TODO (Member B): implement load_table")


def _explode_list_column(df, column):
    """
    TODO: a cell like "a;b;c" -> three separate rows. Return a Series without empty values.
    Hint: df[column].str.split(LIST_SEP).explode().str.strip()  then drop the "" values.
    """
    raise NotImplementedError("TODO (Member B): implement _explode_list_column")


# ---------- Analysis task 1 (required) ----------
def count_certifications(df):
    """
    TODO: count certifications BY TYPE. Return a DataFrame with columns
    current / expired / total (index = certification name), sorted by total, descending.
    Hint: _explode_list_column + value_counts() for current_certs and expired_certs,
    then pd.concat([...], axis=1).fillna(0).astype(int)
    """
    raise NotImplementedError("TODO (Member B): implement count_certifications")


# ---------- Analysis task 2 (required) ----------
def employees_with_expired_certs(df):
    """
    TODO: return the employees that have at least ONE expired certification
    (columns: employee_id, employee_name, primary_skill, expired_certs).
    Hint: expired_certs is "" when there is none -> boolean mask on != "".
    """
    raise NotImplementedError("TODO (Member B): implement employees_with_expired_certs")


# ---------- Extra (bonus) ----------
def avg_experience_per_skill(df):
    """
    TODO: average years_experience for each primary_skill (also show the count).
    Hint: df.groupby("primary_skill")["years_experience"].agg(["count", "mean"])
    """
    raise NotImplementedError("TODO (Member B): implement avg_experience_per_skill")


def count_by_primary_skill(df):
    """TODO: number of employees per primary skill (value_counts)."""
    raise NotImplementedError("TODO (Member B): implement count_by_primary_skill")


# ---------- Visualization (bonus +0.5) ----------
def plot_certifications(cert_table):
    """
    TODO: stacked bar chart of current vs expired per certification.
    Save to os.path.join(PLOTS_DIR, "certifications_by_type.png"). Title + axis labels!
    """
    raise NotImplementedError("TODO (Member B): implement plot_certifications")


def plot_skill_distribution(skill_counts):
    """TODO: bar chart of employees per primary skill -> plots/skill_distribution.png"""
    raise NotImplementedError("TODO (Member B): implement plot_skill_distribution")


def plot_experience_vs_expired(df):
    """
    TODO: % of employees with an expired certification, for each value of years_experience
    -> plots/experience_vs_expired.png.
    Note: every employee has exactly 2 current certs, so 'experience vs current certs'
    would be a flat line. Check this yourself and explain it in the report!
    """
    raise NotImplementedError("TODO (Member B): implement plot_experience_vs_expired")


def run_analysis(df=None):
    """
    TODO: glue function. Create RESULTS_DIR and PLOTS_DIR (os.makedirs, exist_ok=True),
    load the table if df is None, run every analysis, print the results,
    save each result to results/*.csv, and create the plots.
    """
    raise NotImplementedError("TODO (Member B): implement run_analysis")


if __name__ == "__main__":
    # Quick self-test: python analysis.py   (needs output.csv from Member A)
    run_analysis()
