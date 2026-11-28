# Materials creator memory
- Released: M01 Harvest Rush stages 1–4 (22 tests). Next: stages 5–7 before 2026-12-19, 8–10 before 2026-12-26, 11–15 before 2027-01-02. M02 starter before 2027-01-16.
- Conventions: tests extend res://tests/course_test.gd; file names test_stage_NN_<slug>.gd; GUT 9.7.1; check.ps1 uses Start-Process (PowerShell 5.1 turns native stderr into fatal errors otherwise).
- Godot 4.4+ stores run/main_scene as "uid://…", so use main_scene_path() in course_test.gd.
- Reference solutions go only in the scratchpad (one existed at scratchpad/m01_reference for stages 1–4; it may be gone).
- Course data: tools/course_builder/*_data.py → build.py validates daily budgets (Sat/Sun 210, else 60) and resource IDs.
- [Resource roles rule](feedback_resource_roles.md): every scheduled use needs a role in roles_data.py; paid non-books only Supplement
