"""
flatten.py : flatten the nested JSON and export output.csv
Description: Flattens nested employee data into a tabular format for CSV export.

"""
import pandas as pd

from config import COLUMNS, LIST_SEP, OUTPUT_CSV


def _join(values):
    """ tun a list into 1 string joined with LIST_SEP, e.g. ["a","b"] -> "a;b".
    Return "" if values is None or empty.
    """
    if not values:
        return ""
    return LIST_SEP.join(str(v) for v in values)
    


def flatten_employee(emp):
    """
    flatten 1 employee dict into a list of flat dicts (one dict per project/task).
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
    """
    
    contact = emp.get("profile", {}).get("contact", {})
    address = contact.get("address", {})
    location = address.get("location", {})
    timezone = location.get("geo", {}).get("timezone", {})

    rows = []
    for project in emp.get("profile", {}).get("projects", []) or []:
        for task in project.get("tasks", []) or []:
            #skills/certifications are stored under the task's assignedto
            person = task.get("assignedTo", {}) or {}
            skills = person.get("skills", {}) or {}
            exp = skills.get("experience", {}) or {}
            certs = exp.get("certifications", {}) or {}
            meta = certs.get("meta", {}) or {}

            rows.append({
                "employee_id": emp.get("id", person.get("id", "")),
                "employee_name": emp.get("name", person.get("name", "")),
                "email": contact.get("email", ""),
                "city": address.get("city", ""),
                "state": location.get("state", ""),
                "country": location.get("country", ""),
                "timezone": timezone.get("name", ""),
                "project_id": project.get("projectId", ""),
                "project_name": project.get("name", ""),
                "task_id": task.get("taskId", ""),
                "task_description": task.get("description", ""),
                "primary_skill": skills.get("primary", ""),
                "secondary_skills": _join(skills.get("secondary")),
                "years_experience": exp.get("years", None),
                "domains": _join(exp.get("domains")),
                "current_certs": _join(certs.get("current")),
                "expired_certs": _join(certs.get("expired")),
                "certs_verified": meta.get("verified", None),
                "certs_last_updated": meta.get("lastUpdated", ""),
            })
    return rows

    


def build_dataframe(employees):
    """Flatten all employees into one pandas DataFrame with the agreed columns."""
    all_rows = []
    skipped = 0
    for emp in employees:
        try:
            all_rows.extend(flatten_employee(emp))
        except (AttributeError, TypeError) as e:  # malformed record: skip but count
            skipped += 1
            print(f"[flatten] skipped a bad record ({e})")
    if skipped:
        print(f"[flatten] {skipped} record(s) skipped")
    return pd.DataFrame(all_rows, columns=COLUMNS)


def export_csv(df, path=OUTPUT_CSV):
    """save the flat table to CSV with clean headers"""
    df.to_csv(path, index=False, encoding="utf-8")
    print(f"[flatten] Saved {len(df)} rows x {len(df.columns)} columns -> {path}")


if __name__ == "__main__":
    from loader import load_json
    export_csv(build_dataframe(load_json()))
