---
name: course-rebuild
description: "Change course content (weeks, plans, resources, grading text) in tools/course_builder data and regenerate the syllabus/schedule PDFs, webpages, week guides and book list."
---

# Course rebuild

1. **Edit only the data:** `tools/course_builder/course_data.py` (M1–M2), `course_data_m3_m5.py`, `course_data_m6_m8.py` (plans), `resources_data.py` (resources, via resource-guardian when new links are involved), `roles_data.py` (Primary/Supplement/Reference per topic; every scheduled resource needs a role or the build stops), `build.py` (layout or policy text such as grading).
   - Plan entry: `(day, minutes, STRATEGY, resource_id or None, "text")`. Days must sum to **Sat/Sun 210, Mon–Fri 60**. Strategies: READ SKIM WATCH CODE REBUILD BUILD DRILL DESIGN PLAY ART WRITE EVAL EXAM.
   - Keep resource IDs stable; never hand-edit the generated outputs.
2. **Validate + build:** `python -I tools/course_builder/build.py --pdf`. It must print `OK: 59 weeks …` and both `pdf:` lines. Fix every validation message.
3. **Attendance:** the register is only rewritten with `--attendance`, which refuses if marks exist. If weeks or dates changed after marks exist, edit the register rows by hand.
4. **Spot-check:** open the changed week's `SyllabusandOutline/Weeks/Wnn.md`. For layout changes, screenshot the HTML with Edge headless (`msedge --headless=new --screenshot=… --window-size=1200,1800 file:///…`).
5. Report which weeks changed and the new totals. The orchestrator commits.
