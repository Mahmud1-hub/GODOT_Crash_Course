---
name: week-rollover
description: "Orchestrator's weekly upkeep, run in the first session of each course week (Saturday) or when the boot snapshot shows a new week: dues, stage releases, inbox pruning, state refresh."
---

# Week rollover (orchestrator)

1. **Close last week:** make sure every day has an attendance mark (unlogged past days → `A` unless excused), then run `python -I tools/session/attendance.py`.
2. **Look 7–14 days ahead** (`SyllabusandOutline/Weeks/W<n+1>.md` and `W<n+2>.md`):
   - Stages due in the next 14 days but not released → delegate to materials-creator (agent-handoff + stage-release).
   - A new module starts within 14 days → its starter project must exist (stage-release B). At the module start, have resource-guardian run link-audit.
   - Exam week next → remind Rimon of the project deadline (Saturday 23:59) and the formats.
3. **Inboxes:** delete ticked `- [x]` items older than 7 days from `AgentHub/inbox/*.md`. Flag unticked items older than 14 days.
4. **Refresh** `AgentHub/COURSE_STATE.md` (week, attendance %, streak, grades, weak spots, next tasks; ≤ 30 lines) and `Emergencies/ACTION_ITEMS.md`. Trim `agent_log.md` to the last 100 lines if it has grown beyond that (older history stays in git).
5. Commit `Week <n> rollover` and push. Give Rimon a 3-line heads-up for the week: focus, project stages, Friday evaluation topic.
