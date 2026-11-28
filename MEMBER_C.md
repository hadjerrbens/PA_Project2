# MEMBER C: Loading, exploration, video, and packaging

**Grade weight:** correct loading and parsing (1.0 pt), Part B (video), the report merge (1.0 pt shared) and the final zip.
**Your branch:** `member-c`

## Your files (only edit these)
| File | What it is |
|---|---|
| `loader.py` | load JSON and explore the structure (5 functions marked `TODO`) |
| `video_metadata.py` | Part B (3 functions marked `TODO`) |
| `make_sample_video.py` | optional helper that creates a test video |
| `json_analysis.py` | main runner. It is already written; you only keep it working. |
| `report/section_C.md` | your report sections ("Data and structure" + "Challenges") |
| `report/report.md` | the merged final report |

**Do not edit:** `config.py`, `flatten.py`, `analysis.py`, `check_output.py`, or the other members' report sections.

## Build it in this order

**Part A, steps 1-2 (`loader.py`)**
1. `load_json()`: `json.load`, return the list under `"employees"`, with clean error messages.
2. `print_top_level()`: root type, and each key with its type and length.
3. `print_one_record()`: `json.dumps(..., indent=2)`.
4. `explore()`: the recursive one. Dict means recurse into values, list means recurse into items, anything else is a leaf to count.
5. `print_structure()`: loop over all employees, share one `Counter`, print a table.
6. **Done when:** `python loader.py` prints the structure, and you can see all the nesting levels.

**Part B (`video_metadata.py`)**
1. Pick a real video (short, a few MB) and put it in `data/`. Or run `python make_sample_video.py` for a test clip.
2. `extract_metadata()`: width, height, FPS, total frames, duration (frames / fps), file format.
3. `save_metadata()` writes `video_metadata.json`. `main()` reads the path from the command line.
4. **Test the error cases:** a wrong path, and a file that isn't a video. Print a clean message, don't crash.
5. **Done when:** `python video_metadata.py data/yourvideo.mp4` works and `python check_output.py` shows the **C:** lines as PASS.

**Report and packaging**
1. Write `report/section_C.md`: data and structure (2,055 employees, 1 project and 1 task each, about 10 nesting levels, key fields, no `department` or `manager` in this file), the video part, and the challenges.
2. Merge `section_A`, `section_B` and `section_C` into `report/report.md` in this order: Data and structure, Approach, Key results, Challenges. Keep it to **2 pages max**, then export it to PDF or DOCX.
3. Package (see README, "Final packaging").

## Contract with the team
- `json_analysis.py` calls `loader` (you), `flatten` (A), `analysis` (B). If someone renames a function, the runner breaks. Run `python json_analysis.py` after each merge.
- You don't edit anyone else's file. If you find a bug in it, tell the owner.

## Questions you should be able to answer
- How does `explore()` handle dicts vs lists?
- Why `cap.release()` in a `finally` block?
- Why is `duration = total_frames / fps`, and what if `fps` is 0?
- Why does `explore` write lists as `name[]`?

## Git
```bash
git checkout member-c
git add loader.py video_metadata.py report/section_C.md
git commit -m "C: loader and video metadata"
git push
```
You are also the one who merges the other branches into `main` at the end.
