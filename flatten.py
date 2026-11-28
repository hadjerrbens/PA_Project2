"""
flatten.py - MEMBER A owns this file.

Student(s): <names>
Project: Project 2, Part A steps 3 and 6: flatten the nested JSON and export output.csv
Description: <write 1-2 lines about what this module does>
AI-generated code: <X>%. We confirm that we understand all the code.
"""
import pandas as pd

from config import COLUMNS, LIST_SEP, OUTPUT_CSV


def _join(values):
    """
    TODO: turn a list into ONE string joined with LIST_SEP, e.g. ["a","b"] -> "a;b".
    Return "" if values is None or empty.
    """
    raise NotImplementedError("TODO (Member A): implement _join")


def flatten_employee(emp):
    """
    TODO: flatten ONE employee dict into a LIST of flat dicts (one dict per project/task).
    Each dict must have exactly the keys in config.COLUMNS.

    Where the data lives (see the structure in README.md):
      emp["id"], emp["name"]
      emp["profile"]["contact"]["email"]
      emp["profile"]["contact"]["address"]["city"]
      emp["profile"]["contact"]["address"]["location"]["state" / "country"]
      emp["profile"]["contact"]["address"]["location"]["geo"]["timezone"]["name"]
      emp["profile"]["projects"][i]["projectId" / "name"]
        ["tasks"][j]["taskId" / "description"]
          ["assignedTo"]["skills"]["primary" / "secondary"]
            ["experience"]["years" / "domains"]
              ["certifications"]["current" / "expired"]
              ["certifications"]["meta"]["verified" / "lastUpdated"]

    Rules:
      - use .get(key, default) at EVERY level so missing data never crashes
      - loop over projects, and inside it over tasks
      - lists (secondary, domains, current, expired) go through _join()
    """
    raise NotImplementedError("TODO (Member A): implement flatten_employee")


def build_dataframe(employees):
    """
    TODO: call flatten_employee() on every employee, collect all rows,
    and return pd.DataFrame(rows, columns=COLUMNS).
    Bonus: wrap each call in try/except and count the records you had to skip.
    """
    raise NotImplementedError("TODO (Member A): implement build_dataframe")


def export_csv(df, path=OUTPUT_CSV):
    """
    TODO: save the DataFrame to `path` as CSV (index=False, encoding="utf-8")
    and print how many rows and columns were saved.
    """
    raise NotImplementedError("TODO (Member A): implement export_csv")


if __name__ == "__main__":
    # Quick self-test: python flatten.py
    from loader import load_json
    export_csv(build_dataframe(load_json()))
