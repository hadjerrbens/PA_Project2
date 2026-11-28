# MEMBER B: Analysis and visualization

**Grade weight:** clear analysis and exported results (1.0 pt) and the visualization bonus (+0.5).
**Your branch:** `member-b`

## Your files (only edit these)
| File | What it is |
|---|---|
| `analysis.py` | your code (functions marked `TODO`) |
| `report/section_B.md` | your report section ("Key results / visualizations") |

**Do not edit:** `config.py`, `loader.py`, `flatten.py`, `video_metadata.py`, `json_analysis.py`, `check_output.py`, or the other members' report sections. Never edit `output.csv` by hand.

## The data you receive
`output.csv` from Member A, with the columns in `config.COLUMNS`. List columns (`current_certs`, `expired_certs`, ...) are strings like `"a;b"`.

## Build it in this order
1. **While waiting for A's file,** make a tiny fake CSV with 5 rows and the same columns, and develop against it. Don't wait.
2. **`load_table()`:** `pd.read_csv(path, keep_default_na=False)`.
3. **`_explode_list_column()`:** `split` then `explode`. Test: `"a;b"` becomes 2 rows, `""` becomes 0 rows.
4. **Required analysis 1:** `count_certifications()`.
5. **Required analysis 2:** `employees_with_expired_certs()`.
6. **Extra:** `avg_experience_per_skill()` and `count_by_primary_skill()`.
7. **Plots** (bonus): `plot_certifications`, `plot_skill_distribution`, `plot_experience_vs_expired`. Every plot needs a title and axis labels.
8. **`run_analysis()`:** glue everything together: print, save CSVs to `results/`, save PNGs to `plots/`.
9. **Done when:** `python analysis.py` runs on the real `output.csv` and `python check_output.py` shows all the **B:** lines as PASS.
10. Fill in the header comment and write `report/section_B.md`.

## Think before you plot
Check the data for yourself, because some "obvious" plots turn out to be useless. For example, count how many current certifications each employee has. If every employee has the same number, a plot of "current certs vs experience" is a flat line. Mention what you checked in the report, because it shows real analysis.

## Report section (about 1/2 page)
For each result: the number plus 1-2 lines of meaning, and the plots from `plots/`. Numbers without interpretation lose marks.

## Contract with the team
- You **read** `output.csv` using the column names in `config.COLUMNS`. If something is wrong in it, tell A.
- You write only inside `results/` and `plots/`.

## Questions you should be able to answer
- Why do we `explode` the cert columns?
- What does `groupby("primary_skill")["years_experience"].agg(["count", "mean"])` do?
- Why is "expired" a non-empty-string check?
- Why `matplotlib.use("Agg")`?

## Git
```bash
git checkout member-b
git add analysis.py results plots report/section_B.md
git commit -m "B: certification analysis"
git push
```
