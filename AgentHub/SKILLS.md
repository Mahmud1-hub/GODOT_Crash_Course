# Skills and scripts registry

Repeated work is **systemized**: a skill holds a procedure (only its one-line description loads each session; the body loads when invoked), and a script does mechanical work deterministically for almost no tokens. Rule: a task done manually a second time becomes a skill or script.

## Skills (`.claude/skills/<name>/SKILL.md`)
| Skill | Used by | Trigger |
|---|---|---|
| `agent-handoff` | orchestrator | every delegation: brief → verify → relay → commit |
| `end-session` | orchestrator (+ tutor for feedback) | "session done" |
| `week-rollover` | orchestrator | first session of each course week |
| `weekly-evaluation` | tutor prepares and grades, orchestrator administers | Friday evaluation, module exams |
| `grade-project` | tutor-evaluator | exam-week project submissions |
| `stage-release` | materials-creator | stages due within 14 days; new module starter |
| `course-rebuild` | materials-creator (or orchestrator for tiny fixes) | any change to weeks, plans, policies or documents |
| `link-audit` | resource-guardian | module start; on request |
| `godot-upgrade` | orchestrator → guardian → creator | new stable Godot release |

## Scripts
| Script | Does | Command |
|---|---|---|
| `tools/session/session_start.py` | boot snapshot (SessionStart hook) | automatic; `COURSE_TODAY=YYYY-MM-DD` to test a date |
| `tools/session/attendance.py` | recompute attendance summary, streaks, week lines | `python -I tools/session/attendance.py` (`--check` = read-only) |
| `tools/session/new_log.ps1` | create/reopen today's session log | Rimon: double-click `Sessions/new_log.bat` |
| `tools/resources/link_audit.py` | check all resource URLs + YouTube metadata | `python -I tools/resources/link_audit.py` (`--no-yt` = fast) |
| `tools/course_builder/build.py` | validate course data + generate all documents | `python -I tools/course_builder/build.py --pdf` |
| `Projects/*/check.bat` (`check.ps1`) | run stage tests, unlock the next stage | Rimon: double-click; agents: `check.ps1 -NoPause` |
| `tools/ci/run_stage_tests.sh` | CI stage tests on push | GitHub Actions |

## Making a new skill
`.claude/skills/<kebab-name>/SKILL.md` with frontmatter `name` + a **quoted** `description` (≤ 200 characters; say *when* to use it; quoting avoids YAML cutting the text at `#`), then numbered, specific steps. Prefer calling scripts over describing manual steps. Add a row above and commit.
