# Action Items: what's needed, due, or missing

> This is a live tracker that Claude updates every session. Newest changes are at the top of each list.
> 🔴 = blocks the course start · 🟡 = due soon · 🟢 = later / nice to have
> _Last updated: 2026-11-29_

**Course starts: Saturday 5 December 2026** (the boot snapshot shows the live countdown) · Week 1 guide: `SyllabusandOutline/Weeks/W01.md`

---

## For Rimon

| | Item | Due | Guided suggestion |
|---|---|---|---|
| 🔴 | **Read the syllabus** | before Sat 5 Dec | `SyllabusandOutline/Syllabus.pdf`. Read at least *The programme at a glance*, *How this course teaches*, *Evaluation* and *Module 1* (about 25 pages). Skim the rest. Questions or changes → tell Claude **before** Week 1. |
| 🟡 | **Turn on GitHub Pages** (one-time, 1 minute) | before Sat 5 Dec | GitHub → your repo → **Settings → Pages** → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)` → **Save**. After about 1 minute your hub is live at https://mahmud1-hub.github.io/GODOT_Crash_Course/. Until then, open `index.html` locally by double-clicking it. |
| 🟡 | **Get a pixel-art editor** | Thu 10 Dec (W1) | **Aseprite** (about $20, recommended) or **Pixelorama** (free). Week 1 Thursday uses it. |
| 🟡 | **Decide on the 3 recommended books** | W2 (Pixel Logic), W4 (Theory of Fun), W20 (Art of Game Design) | Buying them is recommended. If not, the free substitutes are listed in `Book_listings/Books.md`. |
| 🟡 | **Open Godot once + run `check.bat`** | before Sat 5 Dec | `Engine/Godot_v4.7.2-stable_win64.exe` → Scan `Projects` → open **M01 Harvest Rush**. Then double-click `Projects/M01_Foundations/check.bat`: you should see Stage 1 "NOT YET" with hints. That's correct, and Stage 1 is your first task on Sunday. |
| 🟢 | Try one practice session log | before Sat 5 Dec | Double-click **`Sessions/new_log.bat`** (it creates today's log with date and start time and opens Notepad), write 3 lines, then say "session done". It's a dry run and not counted. |
| 🟢 | Tell Claude about known busy days or holidays in Dec–Jan | anytime | They'll be marked **E/H** instead of Absent. |
| 🟢 | Android: Developer Options + USB debugging | Module 7 (W47) | Not needed yet. |

## For Claude

| | Item | Due | Notes |
|---|---|---|---|
| 🟡 | **M01 Stages 5–7** (specs + tests, verified on reference and empty) | before Sat 19 Dec (W3) | Player movement, clamp, spawner |
| 🟡 | Run Weekly evaluation 1 | Fri 11 Dec | When Rimon says "start weekly evaluation" (`weekly-evaluation` skill) |
| 🟢 | M01 Stages 8–10 / 11–15 | before W4 (26 Dec) / W5 (2 Jan) | |
| 🟢 | M02 starter project | before W7 (16 Jan 2027) | |
| 🟢 | Upgrade to Godot 4.8 when stable | on release | 4.8 RC1 came out 27 Nov 2026. Test the projects first, then update the course data and rebuild |
| 🟢 | Re-check links each module | at each module start | Rebuild the docs if anything moved |

## Done ✅
- 2026-11-29: Repeated tasks systemized: 9 on-demand skills + scripts (attendance, link audit, new log); registry `AgentHub/SKILLS.md`
- 2026-11-29: 5-agent system (orchestrator + 4 sub-agents), AgentHub, session boot hook, lean CLAUDE.md
- 2026-11-28: **Course v1.0 built**: Syllabus PDF (102 pp), Schedule PDF (30 pp), schedule and resources webpages, 59 week guides, book list, hub page, full 59-week attendance register
- 2026-11-28: **M01 Harvest Rush starter** with GUT 9.7.1, `check.bat`, stages 1–4 (22 verified tests); GitHub Actions CI green
- 2026-11-28: All links in your notes reviewed (18 rejected, with reasons on the resources page); 172 resources catalogued
- 2026-11-28: Advanced Nine transcripts fetched and analysed → `Other_Materials/AdvancedNine_Takeaways.md`
- 2026-11-28: Godot 4.7.2 installed in `Engine/` (portable, checksum verified)
- 2026-11-28: Folders, session-log and attendance systems; `/end-session` and weekly-evaluation routines
- 2026-11-28: Git and GitHub backup set up; interview done; plan approved; CodeCrafters method adopted
