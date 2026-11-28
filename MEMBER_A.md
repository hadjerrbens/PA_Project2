# MEMBER A: Flattening and export

**Grade weight:** accurate extraction and flattening (1.5 pts), the biggest block.
**Your branch:** `member-a`

## Your files (only edit these)
| File | What it is |
|---|---|
| `flatten.py` | your code (4 functions to write, all marked `TODO`) |
| `report/section_A.md` | your report section ("Approach") |

**Do not edit:** `config.py`, `loader.py`, `analysis.py`, `video_metadata.py`, `json_analysis.py`, `check_output.py`, or the other members' report sections.

## Build it in this order
1. **Understand the data first.** Open `data/employees-10-level_5MB.json` in https://jsonformatter.org/json-viewer and follow the structure diagram in `README.md`. Find where the skills and certifications live (hint: under the task, in `assignedTo`).
2. **`_join(values)`:** list to `"a;b;c"`, and `""` for None or empty. Test it by hand with 3 inputs.
3. **`flatten_employee(emp)`:** start with just `employee_id`, `employee_name`, `email`. Then add the rest column by column, and test on `employees[0]`. Use `.get(key, default)` at every level.
4. **`build_dataframe(employees)`:** loop, collect, `pd.DataFrame(rows, columns=COLUMNS)`.
5. **`export_csv(df)`:** `to_csv(..., index=False)`.
6. **You can work without C.** Until `loader.py` is done, load the data yourself while testing:
   ```python
   import json; emps = json.load(open("data/employees-10-level_5MB.json"))["employees"]
   ```
7. **Done when:** `python flatten.py` runs and `python check_output.py` shows all the **A:** lines as PASS.
8. **Edge-case test (for the report):** delete a field from a copy of one employee (e.g. `certifications`) and check that nothing crashes.
9. Fill in the header comment (names, description, AI-%) and write `report/section_A.md`.

## Contract with the team
- You **write** `output.csv`. B **reads** it. The columns are in `config.COLUMNS`. Never rename or reorder them without telling everyone.
- Tell B as soon as a first version of `output.csv` exists (push to your branch).

## Report section (about 1/3 page)
How each employee becomes one row, how missing data is handled, why lists are joined with `;`, and the note that the PDF's suggested columns (`department`, `manager`, `status`, `hours_spent`, `technologies_used`, `completion_date`) don't exist in this file.

## Questions you should be able to answer
- Why does the skills data sit under `tasks[].assignedTo`?
- Why do list fields become `;`-joined strings?
- What happens if an employee has 2 projects?
- Why `.get(key, default)` instead of `dict[key]`?

## Git
```bash
git checkout member-a
git add flatten.py report/section_A.md
git commit -m "A: flatten_employee done"
git push
```
