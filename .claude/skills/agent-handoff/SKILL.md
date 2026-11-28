---
name: agent-handoff
description: "Orchestrator procedure to delegate a task to a course sub-agent, then verify its report and relay state, inbox notes, log and commit. Use for every delegation."
---

# Agent handoff (orchestrator)

## 1. Before delegating (economy check)
- Is it a one-line fact already in context? Answer it yourself.
- Can related work be batched into one brief? Batch it.
- Pick the agent with the routing table in `.claude/agents/orchestrator.md`.

## 2. Brief (headings from `AgentHub/HANDOFF_TEMPLATE.md`)
Task · Why / Rimon's words · Current state (only relevant facts: week, module, stage, related reports) · Read first (**paths only**, always including `AgentHub/inbox/<agent>.md`, plus the skill to invoke if one applies, e.g. "invoke the stage-release skill") · Constraints (no git, scope, deadline) · Return (report template).
Call the Agent tool with `subagent_type: <agent>`. It runs in the background: continue other work and **never predict its result**.

## 3. Verify the report (supervisor)
| Report touches | Check yourself |
|---|---|
| Stage specs/tests | Run `powershell -NoProfile -ExecutionPolicy Bypass -File Projects/<p>/check.ps1 -NoPause`. New stages must fail with hints on the real project. **Restore `.course/stage.txt`** if the run advanced it and Rimon hadn't earned it |
| Course data | `python -I tools/course_builder/build.py` prints `OK:` |
| Resources | `python -I tools/resources/link_audit.py --no-yt` (or the IDs it changed) |
| Grades/evaluations | The record file exists and the Gradebook row matches |
Something wrong → SendMessage the same agent ID with the exact correction.

## 4. Relay
1. `AgentHub/COURSE_STATE.md` ← "State changes" (stay ≤ 30 lines; replace, don't append history).
2. `AgentHub/inbox/<recipient>.md` ← each "Notes for other agents" as `- [ ] YYYY-MM-DD: note (from <agent>)`.
3. `AgentHub/agent_log.md` ← `- YYYY-MM-DD · agent · task → result (files)`.
4. `Emergencies/ACTION_ITEMS.md` if dues changed.
5. Tell Rimon the "For Rimon" part in plain words.
6. Commit with a clear message (ends with the Co-Authored-By line) and `git push`.
