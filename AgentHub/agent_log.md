# Agent log (append-only, newest at the bottom)

Format: `YYYY-MM-DD HH:MM · agent · task → result (files)`. Written by the orchestrator after each delegation.

- 2026-11-29 · orchestrator · Built the 5-agent system (agents, AgentHub, boot hook, lean CLAUDE.md) → see commit
- 2026-11-29 · course-instructor (pipeline test, simulated: the agent types register next session) · Sat 5 Dec plan + missed-day attendance rule → correct, report format OK (no files changed)
- 2026-11-29 · resource-guardian (real agent, link-audit skill, --no-yt) · 103 web URLs, 0 failures, 4 expected bot-blocks → memory updated only
- 2026-11-29 · materials-creator · Primary/Supplement/Reference labels per topic → 115 groups, build-enforced; paid non-books only Supplement (tools/course_builder/roles_data.py, build.py, all generated docs). Orchestrator fixed the Aseprite setup line to free-first
- 2026-11-29 · resource-guardian · free-first audit → no better free Primary found; +2 paid optional Supplements in 1.1 (GDQuest 2D, GameDev.tv Godot 4 2D); 4 shelf items placed; link audit 0 failures (resources_data.py, roles_data.py)
- 2026-11-29 · orchestrator · Versatile assessment (Rimon's request): module finals tiered by topic nature (60/40 M1,M3 · 65/35 M6 · 70/30 M2,M4,M5,M7,M8) with per-tier exam timetables (hands-on adds Tue debug-and-extend) and a written ≥ 50% gate floor; weekly evals get a per-week quiz/task mix from each week's theory share (13 theory / 15 balanced / 17 hands-on, EVAL_MIX_OVERRIDES for deep weeks); FTE 50/35/15 with tiered paper points 14/11/10. Propagated to syllabus, schedule, week guides, Gradebook, evaluations README, attendance register, weekly-evaluation skill, tutor memory (course_data.py, course_data_m6_m8.py, build.py)
