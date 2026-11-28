# CLAUDE.md: Godot Crash Course (lean boot file, loaded every session and by every sub-agent)

**Project:** a 59-week, 8-module, project-based Godot 4.7 course (2D RPGs: cozy life-sim + turn-based JRPG) for **Rimon** (GitHub `Mahmud1-hub`), running Sat 2026-12-05 → Fri 2028-01-21. Weeks run Sat→Fri; the weekly evaluation is on Friday. The original brief is `Master_Prompt.txt` (read-only). Full detail (interview, method mapping, decisions log, directory map) is in `AgentHub/PROJECT_REFERENCE.md`. Read sections only when needed.

## Agent system
- **Main session = Orchestrator & Supervisor** → follow `.claude/agents/orchestrator.md`. Sub-agents: `resource-guardian` (#1, low), `course-instructor` (#2, low), `tutor-evaluator` (#3, high), `materials-creator` (#4, high), defined in `.claude/agents/`.
- **Shared info board:** `AgentHub/`: `COURSE_STATE.md` (live state, ≤ 30 lines), `HANDOFF_TEMPLATE.md` (every brief), `REPORT_TEMPLATE.md` (every result), `inbox/<agent>.md` (cross-agent notes), `agent_log.md`. Sub-agent memory: `.claude/agent-memory/<agent>/`.
- A **SessionStart hook** (`tools/session/session_start.py`) injects a boot snapshot every session (local copy: `AgentHub/last_boot.md`, gitignored). Trust it before re-reading files.
- Sub-agents: start from the brief + your inbox + your memory; never commit or push; end with the report template.

## Where things are
| Need | Path |
|---|---|
| Course content (source of truth) | `tools/course_builder/*_data.py` → `build.py --pdf` regenerates everything. Never hand-edit outputs |
| Week guides / syllabus / schedule / resources | `SyllabusandOutline/Weeks/Wnn.md`, `Syllabus.pdf`, `ScheduleandStrategies/schedule.html`, `Other_Materials/resources.html` |
| Projects (Godot, GUT tests, `check.bat`) | `Projects/00_Sandbox`, `Projects/Mnn_*` (stage number in `.course/stage.txt`) |
| Logs / attendance / grades / due items | `Sessions/YYYY/MM/`, `Attendance/`, `EvaluationsandCertificates/Gradebook.md`, `Emergencies/ACTION_ITEMS.md` |
| Engine (portable, local only) | `Engine/Godot_v4.7.2-stable_win64(_console).exe` |
| Skills (on demand) and scripts | registry: `AgentHub/SKILLS.md` (agent-handoff, end-session, week-rollover, weekly-evaluation, grade-project, stage-release, course-rebuild, link-audit, godot-upgrade; scripts in `tools/`) |

## Standing rules (from Rimon)
1. **Back up everything:** commit and push to `origin main` (https://github.com/Mahmud1-hub/GODOT_Crash_Course) after every meaningful change. Only the orchestrator commits. Repo-local identity: `Rimon <76242573+Mahmud1-hub@users.noreply.github.com>`.
2. **Keep context fresh:** update `AgentHub/COURSE_STATE.md`, `Emergencies/ACTION_ITEMS.md`, memory, and (rarely) this file whenever something changes. Details go to `PROJECT_REFERENCE.md`, not here.
3. **After every study session:** format Rimon's raw log (keep the raw text verbatim), mark attendance (≥ 80% needed for the certificate), review the work, commit and push.
4. **Every resource states when, how long, the strategy, and the order.** Verify facts against the Godot 4.7 docs and live links, and say what wasn't verified.
5. **Mentor, never ghostwrite** Rimon's graded code. Exams are done without AI help. Answer keys stay sealed until grading.
6. **Public repo:** no transcripts, paid material or book PDFs.
7. **Token economy:** read only what the task needs, prefer Grep over full reads of big files, delegate only substantive work, keep briefs and reports short.
8. **Systemize repeated work:** a task done manually a second time becomes a skill (short quoted description, loaded on demand) or a script. Register it in `AgentHub/SKILLS.md`.
