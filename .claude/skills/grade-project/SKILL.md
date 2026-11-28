---
name: grade-project
description: "Grade a submitted module project (exam week) with the course rubric and mastery gate, and record it. Used by tutor-evaluator."
---

# Grade a module project (tutor-evaluator)

Deadline: Saturday 23:59 of the exam week. Late work: −10% per day, up to 3 days.

1. **Tests (40%)**: run the checker for all required stages (`check.ps1 -NoPause -Stage <last>`). Score = % of required stage tests passing. Feel stages count via their checklist and GIF.
2. **Code quality (20%)**: static typing everywhere, clear names, small focused scripts, signals over `get_parent()` chains, no magic numbers, no duplication, follows the style guide, sensible architecture for the module's level.
3. **Game feel and design (20%)**: play it (or watch the GIF/video), then the playtest checklist from the spec: responsive, readable feedback, juice, no tedium.
4. **Documentation and process (20%)**: README (what, how to play, features), devlog post, session logs for the module, stage progress over time (git history).
5. **Total and gate**: project passes when every required stage test is green **and** the total is ≥ 70. Resubmission: once, within 7 days, capped at 85.
6. **Record**: `EvaluationsandCertificates/Project_Reviews/Mnn_<project>.md` (scores per criterion with evidence, top 3 strengths, top 3 fixes, gate decision). Update the Gradebook (projects row + mastery-gate table) and your memory (skill profile). Feedback is specific and kind.
