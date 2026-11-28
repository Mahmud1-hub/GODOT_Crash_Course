# Course builder

The whole course lives in **data files**, and every document is generated from them, so the syllabus, schedule, webpages, week guides and book list can never disagree.

| File | Contains |
|---|---|
| `course_data.py` | Start date, daily time budget, strategies, Modules 1–2, buffer week 1 |
| `course_data_m3_m5.py` | Modules 3–5, buffer week 2 |
| `course_data_m6_m8.py` | Modules 6–8, buffer week 3, gap weeks, the Final Total Evaluation |
| `resources_data.py` | All resources (checked live 2026-11-28) + links reviewed but not used |
| `roles_data.py` | Per week and per topic: which resources are **Primary**, **Supplement** or **Reference**. Every scheduled resource use must have a role (the build stops otherwise) |
| `build.py` | Validates the data (every day's minutes against the budget, every resource reference) and generates everything |

```
python -I tools/course_builder/build.py --pdf          # rebuild everything incl. PDFs (uses Microsoft Edge)
python -I tools/course_builder/build.py --attendance   # rewrite the attendance register (refuses if marks exist)
```

**Outputs:** `SyllabusandOutline/Syllabus.{html,pdf}`, `SyllabusandOutline/Weeks/Wnn.md`, `ScheduleandStrategies/schedule.html`, `ScheduleandStrategies/Schedule{_print.html,.pdf}`, `Other_Materials/resources.html`, `Book_listings/Books.md`, `index.html`.
