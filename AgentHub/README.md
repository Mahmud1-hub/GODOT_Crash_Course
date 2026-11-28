# AgentHub: how the 5 agents work together

Original design: `structureofagents.png` (repo root). Agent instruction files: `.claude/agents/`.

```mermaid
flowchart TB
  R([Rimon]) <--> O
  O["🟢 Orchestrator & Supervisor<br/>main session · effort: medium<br/>routes · briefs · verifies · commits"]
  O -- brief --> G["🔴 #1 Resource Guardian & Optimizer<br/>effort: low"]
  O -- brief --> I["🔴 #2 Course Instructor & Rules Explainer<br/>effort: low · read-only"]
  O -- brief --> T["🟡 #3 Tutor & Evaluator<br/>effort: high"]
  O -- brief --> C["🟡 #4 Resource & Materials Creator<br/>effort: high"]
  G & I & T & C -- report --> O
  O <--> H[("AgentHub/<br/>COURSE_STATE · inbox · agent_log")]
  H -. inbox notes .-> G & I & T & C
  B[["SessionStart hook<br/>boot snapshot"]] --> O
```

## The information loop
1. **Boot:** `tools/session/session_start.py` runs on every session start, resume, `/clear` and compaction. It injects date, course week, today's plan, `COURSE_STATE.md`, git status, unformatted logs, inbox counts and due items (about 35 lines, about 600 tokens).
2. **Brief:** the orchestrator delegates with `HANDOFF_TEMPLATE.md`: task, state facts, paths to read, constraints. Sub-agents start blank, so the brief plus their `inbox/` plus their memory (`.claude/agent-memory/<agent>/`) is their whole context. `CLAUDE.md` is kept lean because every agent loads it.
3. **Report:** every sub-agent ends with `REPORT_TEMPLATE.md`, including *Notes for other agents* and *State changes*.
4. **Supervise:** the orchestrator verifies (tests, build validation, a spot-check), then updates `COURSE_STATE.md`, copies notes into the recipients' `inbox/` files, appends to `agent_log.md`, relays results to Rimon, and commits and pushes.

## Who does what

| Agent | Effort | Writes | Typical triggers |
|---|---|---|---|
| Orchestrator (main) | medium | state, logs, attendance, ACTION_ITEMS, CLAUDE.md, git | every request; "session done" |
| resource-guardian | low | `tools/course_builder/resources_data.py`, own memory | link audits, Godot releases, better resources |
| course-instructor | low | nothing (read-only) | "what today?", rules, deadlines |
| tutor-evaluator | high | evaluations, Gradebook, project reviews, own memory | concepts, hints, code review, Friday evaluations, exams |
| materials-creator | high | `Projects/*/stages` + `tests`, starters, course data, rebuilt docs, own memory | stage releases, new modules, content changes |

## Files
| File | Owner | Purpose |
|---|---|---|
| `COURSE_STATE.md` | orchestrator | live state, ≤ 30 lines (injected every session) |
| `HANDOFF_TEMPLATE.md` / `REPORT_TEMPLATE.md` | - | fixed formats for briefs and results |
| `inbox/<agent>.md` | orchestrator writes, agent ticks | cross-agent notes (`- [ ]` → `- [x]`) |
| `agent_log.md` | orchestrator | one line per delegation |
| `PROJECT_REFERENCE.md` | orchestrator | full project detail moved out of CLAUDE.md |
