# Sessions: your daily study log

**One file per day**, at `Sessions/YYYY/MM/YYYY-MM-DD.md` (e.g. `Sessions/2026/12/2026-12-05.md`). The day a session **starts** is its date, even if you work past midnight.

## Your part (about 2 minutes)
1. **Double-click `Sessions/new_log.bat`**: it creates today's file (date and start time filled in) and opens it in Notepad. Run it again for a second session the same day. Or copy `_TEMPLATE.md` by hand.
2. Write **raw notes** in any style: bullet points, broken English, half sentences, all fine. Try to include:
   - **start and end time** (needed for attendance)
   - what you did, watched, or read
   - what you built or changed
   - what confused you, or questions for Claude
3. Tell Claude: **"session done"** (or run `/end-session`).

If you study twice in one day, add a second `## Session 2` block to the same file.

## Claude's part (after every session)
- **Formats** your raw notes into a clean, structured log. Your **original text is kept word for word** in a collapsible "Raw notes" block at the bottom, so nothing is lost.
- Adds **what changed** in your folders (from git), plus feedback and next steps.
- Marks **attendance** in `Attendance/Attendance_Register.md`.
- Updates `Emergencies/ACTION_ITEMS.md`.
- **Commits and pushes** everything to GitHub.
