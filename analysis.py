import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CSV_FILE = "output.csv"
RESULTS_DIR = "results"
PLOTS_DIR = "plots"
COL_ID = "employee_id"
COL_NAME = "employee_name"
COL_SKILL = "primary_skill"
COL_EXP = "years_experience"
COL_CURRENT = "current_certs"
COL_EXPIRED = "expired_certs"

def explode_list_column(df, col):
    out = df.copy()
    out[col] = out[col].fillna("").astype(str)
    out[col] = out[col].str.split(";")
    out = out.explode(col)
    out[col] = out[col].str.strip()
    return out[out[col] != ""]


def count_items(series):
    return (series.fillna("").astype(str)
            .apply(lambda s: len([x for x in s.split(";") if x.strip()])))



def certifications_by_type(df):
    current = explode_list_column(df, COL_CURRENT)[COL_CURRENT]
    expired = explode_list_column(df, COL_EXPIRED)[COL_EXPIRED]
    table = pd.DataFrame({
        "current": current.value_counts(),
        "expired": expired.value_counts(),
    }).fillna(0).astype(int)
    table["total"] = table["current"] + table["expired"]
    table = table.sort_values("total", ascending=False)
    table.index.name = "certification"
    return table


def employees_with_expired(df):
    has_expired = df[COL_EXPIRED].fillna("").astype(str).str.strip() != ""
    return df[has_expired][[COL_ID, COL_NAME, COL_SKILL, COL_EXP, COL_EXPIRED]]


def skill_distribution(df):
    counts = df[COL_SKILL].value_counts()
    counts.index.name = "primary_skill"
    return counts.rename("employees")


def avg_experience_per_skill(df):
    avg = df.groupby(COL_SKILL)[COL_EXP].agg(["count", "mean"]).round(2)
    return avg.sort_values("mean", ascending=False)


def pct_expired_by_experience(df):
    has_expired = df[COL_EXPIRED].fillna("").astype(str).str.strip() != ""
    tmp = pd.DataFrame({COL_EXP: df[COL_EXP], "has_expired": has_expired})
    grouped = tmp.groupby(COL_EXP)["has_expired"].agg(["count", "mean"])
    grouped["pct_expired"] = grouped["mean"] * 100
    return grouped



def plot_certifications(cert_table):
    fig, ax = plt.subplots(figsize=(10, 6))
    cert_table[["current", "expired"]].plot(
        kind="bar",
        stacked=True,
        ax=ax
        ,color=['#D4A437']
    )
    ax.set_title("Certifications by type (current vs expired)")
    ax.set_xlabel("Certification")
    ax.set_ylabel("Number of employees")
    ax.tick_params(axis="x", rotation=30)

    plt.setp(ax.get_xticklabels(), ha="right")
    fig.tight_layout()
    fig.canvas.draw()
    image = np.asarray(fig.canvas.buffer_rgba())

    plt.imsave(
    os.path.join(PLOTS_DIR, "certifications_by_type.png"),
    image
    )
    plt.close(fig)



def plot_skill_distribution(skill_counts):
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.bar(skill_counts.index.astype(str), skill_counts.values,color=["#C45A24"])
    ax.set_title("Employees per primary skill")
    ax.set_xlabel("Primary skill")
    ax.set_ylabel("Number of employees")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    fig.canvas.draw()
    image = np.asarray(fig.canvas.buffer_rgba())

    plt.imsave(
    os.path.join(PLOTS_DIR, "skill_distribution.png"),
    image
     )
    plt.close(fig)



def plot_experience_vs_expired(df):
    grouped = pct_expired_by_experience(df)
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(grouped.index.astype(str), grouped["pct_expired"],color = ["#808000", "#800000"])
    for bar, n in zip(bars, grouped["count"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height(),
                f"n={n}", ha="center", va="bottom", fontsize=8 )
    ax.set_title("% of employees with an expired certification vs years of experience")
    ax.set_xlabel("Years of experience")
    ax.set_ylabel("% with an expired certification")
    plt.tight_layout()
    fig.canvas.draw()
    image = np.asarray(fig.canvas.buffer_rgba())

    plt.imsave(
        os.path.join(PLOTS_DIR, "experience_vs_expired.png"),
        image
    )
    plt.close(fig)



def run_analysis(df=None):
    os.makedirs(RESULTS_DIR, exist_ok=True)
    os.makedirs(PLOTS_DIR, exist_ok=True)

    if df is None:
        df = pd.read_csv(CSV_FILE)
    print(f"Loaded {len(df)} rows, {len(df.columns)} columns")

    n_before = len(df)
    df = df.drop_duplicates(subset=COL_ID).reset_index(drop=True)
    print(f"Unique employees: {len(df)} (dropped {n_before - len(df)} repeated)")

    cert_counts = certifications_by_type(df)
    cert_counts.to_csv(os.path.join(RESULTS_DIR, "certifications_by_type.csv"))
    print("\nCertifications by type:")
    print(cert_counts)


    expired_emps = employees_with_expired(df)
    expired_emps.to_csv(os.path.join(RESULTS_DIR, "employees_expired_certs.csv"), index=False)
    n_exp = len(expired_emps)
    print(f"\nEmployees with expired certs: {n_exp} of {len(df)} ({100 * n_exp / len(df):.1f}%)")

    skills = skill_distribution(df)
    skills.to_csv(os.path.join(RESULTS_DIR, "skill_distribution.csv"))
    print("\nEmployees per primary skill:")
    print(skills)

    avg_exp = avg_experience_per_skill(df)
    avg_exp.to_csv(os.path.join(RESULTS_DIR, "avg_experience_per_skill.csv"))
    print("\nAverage experience per primary skill:")
    print(avg_exp)

    n_current = count_items(df[COL_CURRENT])
    print("\nCurrent certs per employee (value counts):")
    print(n_current.value_counts())
    if n_current.nunique() == 1:
        print("--> Every employee has the same number of current certs so a plot of "
              "experience vs current certs would be a flat line (no variation to show).")


    plot_certifications(cert_counts)
    plot_skill_distribution(skills)
    plot_experience_vs_expired(df)

    print("\nDone")


if __name__ == "__main__":
    run_analysis()