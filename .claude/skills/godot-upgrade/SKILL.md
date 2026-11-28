---
name: godot-upgrade
description: "Move the course to a new stable Godot version (e.g. 4.8): verify, install portable, test every project, update docs and CI. Orchestrator-led, with resource-guardian and materials-creator."
---

# Godot upgrade

Only for a **stable** release. Never mid-module exam, and never in the week before a module final.

1. **Impact (resource-guardian):** read the release notes and the "upgrading to 4.x" migration guide. List the API, editor or doc-URL changes that touch scheduled topics, by week.
2. **Install (orchestrator):** download `Godot_v<ver>-stable_win64.exe.zip` + `SHA512-SUMS.txt` from github.com/godotengine/godot/releases; `sha512sum -c` must say OK. Unzip next to the old version in `Engine/`; the `_sc_` file already makes it portable. Keep the old exe until everything passes.
3. **Test (materials-creator):** for each project, copy it to a scratch folder and run its stage tests with the new console exe, against the reference solutions where available. Check GUT compatibility (the GUT release notes per Godot version); upgrade `addons/gut` in every project if needed.
4. **Switch:** update the exe name in `Projects/*/check.ps1`, `tools/ci/install_godot.sh` (`GODOT_VERSION`), the `.github/workflows/stage-tests.yml` cache key, `Engine/README.md`, `CLAUDE.md`, `.claude/agents/*.md` and skills that name `4.7.2`, and the version text in `tools/course_builder` (then course-rebuild). Grep for the old version: `grep -rn "4\.7\.2" --include=*.{md,py,ps1,sh,yml,gd} .`.
5. **Verify:** each project's checker behaves the same, CI is green after the push (`gh` isn't installed, so use the public API: `curl -s https://api.github.com/repos/Mahmud1-hub/GODOT_Crash_Course/actions/runs?per_page=1`).
6. Tell Rimon: "back up first; open projects with the new exe; the old one stays as a fallback". Update COURSE_STATE and memory.
