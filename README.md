# Project 2: Data Types Manipulation (starter)

Advanced Programming, 3rd Year Engineering (Data Science), Abdelhamid Ibn Badis University, Mostaganem

**Team:** Member A: `Bensaid Hadjer` | Member B: `Saffih Bouchra` | Member C: `Dellali Fatima`

Part A: JSON analysis and visualization. Part B: video metadata extraction.
**This repo starts from zero:** every `TODO` function is yours to write.

## Quick start

```bash
git clone <repo-url> && cd <repo>
git checkout member-a          # or member-b / member-c
pip install -r requirements.txt
python check_output.py         # shows what is done and what is missing
```

## Who owns what (no conflicts)

**Rule: you only edit your own files.** Need a change in someone else's file? Ask the owner.

| File | Owner | Role |
|---|---|---|
| `loader.py` | **C** | load JSON, explore structure (steps 1-2) |
| `flatten.py` | **A** | flatten + export `output.csv` (steps 3, 6) |
| `analysis.py` | **B** | analysis + plots (steps 4-5) |
| `video_metadata.py`, `make_sample_video.py` | **C** | Part B |
| `json_analysis.py` | **C** | main runner (already written, only calls the other modules) |
| `config.py`, `check_output.py` | nobody alone | shared. Change only if all 3 agree. |
| `report/section_A.md` | A | "Approach" |
| `report/section_B.md` | B | "Key results / visualizations" |
| `report/section_C.md` | C | "Data and structure" + "Challenges" |
| `report/report.md` | C | merged final report (2 pages max) |

Each member has a guide with a build order: **`MEMBER_A.md`, `MEMBER_B.md`, `MEMBER_C.md`**.

## How the pieces connect

```
data/employees-10-level_5MB.json
        |  loader.py (C)       load + explore
        v
   list of employees
        |  flatten.py (A)      flatten + export
        v
    output.csv   <--- the contract: columns defined in config.COLUMNS
        |  analysis.py (B)     analysis + plots
        v
 results/*.csv  plots/*.png

your video --video_metadata.py (C)--> video_metadata.json
```

The only thing shared between A and B is `output.csv` and its column names in `config.py`.
Everyone can work in parallel from day 1, and `python check_output.py` tells you if your part meets the contract.

## Dataset structure

2,055 employees. Each has exactly 1 project with 1 task, nested about 10 levels deep:

```
employees[] -> id, name
  profile
    contact -> email, phone, address -> city, state, country, geo -> lat/long, timezone
    projects[] -> projectId, name
      tasks[] -> taskId, description
        assignedTo -> id, name
          skills -> primary, secondary[]
            experience -> years, domains[]
              certifications -> current[], expired[], meta{verified, lastUpdated}
```

> The PDF suggests columns like `department`, `manager`, `status`, `hours_spent`,
> `technologies_used`, `completion_date`. **They do not exist in this file.** We flatten the fields
> that actually exist and say so in the report.

## The agreed `output.csv` columns (`config.COLUMNS`)

`employee_id, employee_name, email, city, state, country, timezone, project_id, project_name, task_id, task_description, primary_skill, secondary_skills, years_experience, domains, current_certs, expired_certs, certs_verified, certs_last_updated`

Lists inside one cell are joined with `;`.

## Rules for all three

- Clear comments on every major step.
- Missing data handled with `.get()` or `try/except`.
- Header comment at the top of **every** script: names, description, AI-% and "we understand the code".
- Each person can explain their own code out loud.

## Timeline

| When | A | B | C |
|---|---|---|---|
| Day 1 | understand the JSON, write `_join` + `flatten_employee` | write `load_table` + analysis 1-2 on a fake 5-row CSV | `loader.py`, pick a real video |
| Day 2 | `build_dataframe`, `export_csv`, push `output.csv` | run on the real CSV, plots | `video_metadata.py` + error tests |
| Day 3 | edge-case tests, report section | interpretations, report section | merge report, final test, zip |

## Git workflow

- `main` holds the final version only. Each member works on their own branch (`member-a`, `member-b`, `member-c`) and edits only their own files, so merges don't conflict.
- Final merge (Member C): `git checkout main && git merge member-a member-b member-c`, then `python json_analysis.py && python check_output.py`.

## Final packaging (Member C)

1. Run `python json_analysis.py`, `python video_metadata.py <your video>` and `python check_output.py` from a clean clone.
2. Export `report/report.md` to **PDF or DOCX** (2 pages max).
3. Zip these into one `.zip`:
   `json_analysis.py, loader.py, flatten.py, analysis.py, config.py, video_metadata.py,
   output.csv, video_metadata.json, report.pdf, data/, results/, plots/, requirements.txt, README.md`
   (do **not** include `__pycache__`)

## Final checklist

- [ ] Both scripts run from scratch with no edits
- [ ] `check_output.py` shows all PASS
- [ ] `video_metadata.json` made from your own real video
- [ ] Every script has the header comment with the AI-% statement
- [ ] Report is 2 pages or less
- [ ] Everyone can explain their own part

## Grading reference

| Criterion | Points | Owner |
|---|---|---|
| Correct loading and parsing of JSON | 1.0 | C |
| Accurate extraction and flattening | 1.5 | A |
| Clear analysis and exported results | 1.0 | B |
| Code readability and commenting | 0.5 | All |
| Short report | 1.0 | All (C merges) |
| Bonus: visualization | +0.5 | B |
