---
name: weekly-evaluation
description: "Friday weekly evaluation or module exam: prepare (questions, sealed key), grade with the rubric, record. tutor-evaluator prepares and grades; the orchestrator administers."
---

# Weekly evaluation (Friday, 60 min)

The format and weights are defined in the syllabus (§ Evaluation). **Never reveal questions before Rimon starts.**

**Who does what (agent system):** the **tutor-evaluator** prepares and grades; the **orchestrator** administers. Flow: orchestrator briefs tutor → tutor returns **questions only** and keeps the answer key in its own context (not on disk) → orchestrator shows Rimon each part and collects answers → orchestrator SendMessages the answers to the same tutor agent → tutor grades and writes the records (step 4) → orchestrator verifies, marks attendance, commits. If the session dies mid-exam, regenerate new questions.

## 1. Prepare
- Work out the course week (Week 1 = Sat 2026-12-05) and read `SyllabusandOutline/Weeks/Wnn.md`: concepts, big idea, stages.
- Check `Projects/<module>/.course/stage.txt` and the session logs for this week.
- **Read the week's evaluation mix** (the "Friday evaluation mix" line in `Wnn.md`; source `EVAL_MIXES` in `tools/course_builder/course_data.py`). It sets Part A/B points and minutes: Theory-leaning 50/30 (~30/20 min) · Balanced 40/40 (~25/25) · Hands-on-leaning 30/50 (~15/35). Part C is always 20.
- **Weight questions by topic:** inside Part A, give more questions (and points) to the week's deeper conceptual topics; inside Part B, aim the task at the week's most hands-on topic.

## 2. Administer (one part at a time, wait for answers)
- **Part A, concept quiz (mix points: 50/40/30):** 8–18 questions, scaled to the mix, on *this week's* concepts, plus 1–2 spaced-repetition questions from earlier weeks. Mix multiple choice, short answer, "predict the output" (a short GDScript snippet) and "find the bug". Accurate for Godot 4.7; verify any API detail you're unsure of in the docs.
- **Part B, practical micro-task (mix points: 30/40/50):** a 20–35 min task (scaled to the mix) in `00_Sandbox` or a scratch folder, e.g. "write `func ...` that passes these tests". Provide a small GUT test file, then run it headless with `Engine/Godot_v4.7.2-stable_win64_console.exe`. Score = % of tests passing, adjusted for code quality (typing, naming).
- **Part C, process (20 pts):** stages completed on schedule (8), session-log quality (6), attendance this week (6).

## 3. Grade and give feedback
- Score each part and total out of 100. Give feedback that is short, specific and kind: what was strong, the one thing to fix, and the concept to review.

## 4. Record
- Write `EvaluationsandCertificates/Weekly/Wnn_YYYY-MM-DD.md`: the questions, Rimon's answers, model answers, scores per part, feedback.
- Update `EvaluationsandCertificates/Gradebook.md` (weekly table + running grade; the lowest 3 weekly scores are dropped at the end).
- Tutor: update your memory (scores, weak spots) and put drill suggestions in "Notes for other agents". Orchestrator: mark Friday attendance, update `COURSE_STATE.md`, and update `Emergencies/ACTION_ITEMS.md` if a weak area needs a drill.
- Commit and push: `Eval Wnn: <score>/100`.

## Module exams (exam week)
- Timetable and weights per module tier come from `EXAM_TIERS` / `MODULE_TIER` in `course_data.py` (the exam-week guide shows the exact days).
- Practical (Sunday, 3 h): a feature spec + tests, built in a fresh project folder `EvaluationsandCertificates/Module_Exams/Mnn_practical/`. **Balanced/hands-on tiers add a Tuesday debug-and-extend part** (30 min / 1 h): a provided project with seeded bugs to fix, then (hands-on) one small feature to add. Score it inside the practical weight.
- Written: concept tier Mon + Tue (1 h each: concepts, code reading, find-the-bug, design/architecture); balanced Mon 1 h + Tue 30 min design question; hands-on Mon 1 h applied paper.
- **Spread written questions across the module's weeks by depth:** weeks marked Theory-leaning get more written questions; Hands-on-leaning weeks get more practical spec coverage.
- Final = practical/written by module tier: **60/40** M1, M3 (concept) · **65/35** M6 (balanced) · **70/30** M2, M4, M5, M7, M8 (hands-on). In 70/30 modules, write applied questions (code reading, find-the-bug, predict-the-output) rather than definitions. Mastery gate: final ≥ 70% **and written part ≥ 50%**, plus a passing project (rubric in the syllabus). Record in `Module_Exams/` and the Gradebook.
