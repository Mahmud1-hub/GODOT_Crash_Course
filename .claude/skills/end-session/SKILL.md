---
name: end-session
description: Rimon's after-study-session routine. Review the work in all course folders, format Rimon's raw session log, mark attendance, update trackers, then commit and push to GitHub. Use when Rimon says "session done", "I'm done for today", "look at my work and commit", or runs /end-session.
---

# End-of-session routine

Run every step in order. Don't skip a step silently; if one can't be done, say so in the final report.

## 1. Establish the date and what changed
- Get today's date (`date +%F`) and work out the **course week and day**. Week 1 starts Sat 2026-12-05, and weeks run Sat → Fri.
- `git status` and `git diff --stat` across the whole repo to see what Rimon changed (Projects, Sessions, Notes, Assets, Evaluations…).
- Check for any file over 50 MB (`find . -size +50M -not -path './Engine/*' -not -path './.git/*'`). **Never commit a file over 100 MB.** Warn Rimon and suggest Git LFS or ignoring it.

## 2. Format the session log(s)
- Find session logs in `Sessions/YYYY/MM/` without the `<!-- formatted-by-claude -->` marker. If **no log exists** for today, ask Rimon for start/end time and a few notes before marking attendance.
- Rewrite each into this structure, fixing spelling and grammar but **never inventing content**:
  ```
  <!-- formatted-by-claude -->
  # Session: YYYY-MM-DD (Day) · Week N · Module M
  | Start | End | Duration | Planned | Type |
  ## Summary            (2–3 sentences)
  ## What I did
  ## What I learned     (key concepts in Rimon's words, cleaned up)
  ## What I built / changed   (from git: files and what they do)
  ## Problems & questions
  ## Claude's feedback  (short, specific: what's good, what to fix, answers to questions)
  ## Next session       (one concrete goal)
  <details><summary>Raw notes (original, unedited)</summary>
  ...Rimon's original text, VERBATIM...
  </details>
  ```

## 3. Review the work (delegate to tutor-evaluator)
- If `Projects/` changed: delegate to **tutor-evaluator** with a HANDOFF brief (week, module, stage, list of changed files, the session log path). Ask for: stage-checker result, feedback (strength / one fix / one habit), and weak-spot notes. Start it in the background while you do steps 2 and 4.
- If only notes or art changed, skip the tutor: a short note from you is enough (token economy).
- Put the tutor's "For Rimon" feedback into the formatted log under **Claude's feedback**.

## 4. Mark attendance
- Update today's row in `Attendance/Attendance_Register.md` with actual hours, mark (P/L/A/E/H per `Attendance/README.md`), log link, and notes.
- Mark any **past** days with no log as **A**, unless Rimon reported them excused.
- Recompute the Summary table (overall plus per module), current streak, and longest streak. Fill in the week summary line once the week ends.

## 5. Update trackers
- `Emergencies/ACTION_ITEMS.md`: tick done items, add new due items or warnings (for example, attendance below 85%), and update "Last updated".
- `EvaluationsandCertificates/Gradebook.md`: only if an evaluation, exam, or project was submitted or graded.
- `AgentHub/COURSE_STATE.md`: **always** (stage, attendance %, streak, grades, weak spots, next tasks). Keep it ≤ 30 lines.
- `AgentHub/agent_log.md` (one line per delegation) and `AgentHub/inbox/<agent>.md` (relay "Notes for other agents").
- `AgentHub/PROJECT_REFERENCE.md` decisions log and memory: only if a new decision or preference came up.

## 6. Commit and push
- `git add -A` (check that nothing unwanted is staged), then commit with:
  `Session YYYY-MM-DD (W<N>, <type>): <one-line summary>` plus a short body, ending with the required Co-Authored-By line.
- `git push`. Confirm it succeeded.

## 7. Report to Rimon (short)
Attendance mark and streak · one line of feedback · next session's goal · any 🔴 action items.
