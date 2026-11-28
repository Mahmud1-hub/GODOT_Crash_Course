---
name: stage-release
description: "Create and verify new CodeCrafters-style project stages (spec + GUT tests) or a new module starter project. Used by materials-creator before each week needs them."
---

# Stage release (materials-creator)

## A. New stages for an existing project
1. **Inputs:** the stage list in `tools/course_builder/course_data*.py` (module `project.stages`) and the week plan (which stages are due which week). Style reference: `Projects/M01_Foundations/stages/stage_02.md` and `tests/test_stage_02_score_rules.gd`.
2. **Spec** `stages/stage_NN.md`: `# Stage N: Title <difficulty emoji> <Difficulty> · <time> · Week W` → **Your task** → **Spec** (exact table: file path, `class_name`, extends, typed signatures, behaviour, edge cases) → **Concepts** (the story under the hood + official doc links) → **How it's tested** → 3 hints in `<details>` (nudge → approach → near-solution, never full code).
3. **Tests** `tests/test_stage_NN_<slug>.gd`: `extends "res://tests/course_test.gd"`. Load scripts with `load_script_or_fail(path, hint)`; guard with `require_method` / `require_property`; every assert message says what to fix. Test pure logic where possible; scenes via `add_child_autofree(load(..).instantiate())`. Feel stages: a playtest checklist + GIF requirement in the spec instead of tests.
4. **Verify (mandatory):**
   - Scratch copy: `cp -r Projects/<p> <scratchpad>/<p>_ref` (delete `.godot`), write a **reference solution** there, set `.course/stage.txt` to the last new stage, run `check.ps1` with `$godot` replaced by `E:\GODOT_Crash_Course\Engine\Godot_v4.7.2-stable_win64_console.exe` and `-NoPause` → **all green**.
   - Same copy: introduce one logic bug and one parse error → readable `[Failed]` messages, no crash.
   - Real project: `check.ps1 -NoPause -Stage <current>` must still behave. **Never let the real `.course/stage.txt` advance**: restore it if it did.
   - Delete the reference solution from the repo if one landed there by mistake. It must never be committed.
5. Update `stages/README.md`: "Released so far" and the table. Report exact checks and results in "Verified".

## B. New module starter project
Copy the scaffold from `Projects/M01_Foundations`: `project.godot` (rename `config/name`, keep the 4.7 features, pixel-art settings and GUT plugin), `addons/gut/` (with LICENSE), `check.bat`, `check.ps1`, `tests/course_test.gd`, `.course/stage.txt` = `1`, empty `scenes/ scripts/ assets/` with `.gitkeep`, a `README.md`, and `stages/README.md` with the full stage table from course data. Then do A for the first week's stages. Run the real checker once (stage 1 should fail with hints). CI picks it up automatically.
