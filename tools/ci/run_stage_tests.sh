#!/usr/bin/env bash
# CodeCrafters-style "git push to test" for every course project.
# For each project with .course/stage.txt:
#   - PASSED stages (1 .. current-1) must still pass  -> regression guard (fails the build)
#   - the CURRENT stage is run and reported only       -> work in progress is fine
set -uo pipefail
GODOT="${GODOT_BIN:?GODOT_BIN not set}"
SUMMARY="${GITHUB_STEP_SUMMARY:-/dev/stdout}"
overall=0

tests_for() {  # $1=project dir, $2=from stage, $3=to stage
  local list="" f
  for ((i=$2; i<=$3; i++)); do
    for f in "$1"/tests/test_stage_$(printf '%02d' "$i")_*.gd; do
      [ -e "$f" ] && list+="res://tests/$(basename "$f"),"
    done
  done
  echo "${list%,}"
}

run_gut() {  # $1=project dir, $2=comma list
  "$GODOT" --headless --path "$1" -s addons/gut/gut_cmdln.gd "-gtest=$2" -gexit -glog=1 -gdisable_colors
}

echo "## Stage tests" >> "$SUMMARY"
for stagefile in Projects/*/.course/stage.txt; do
  proj="$(dirname "$(dirname "$stagefile")")"
  current="$(tr -dc '0-9' < "$stagefile")"
  name="$(basename "$proj")"
  echo "::group::$name (current stage $current)"
  "$GODOT" --headless --path "$proj" --import > /dev/null 2>&1 || true

  passed="$(tests_for "$proj" 1 $((current - 1)))"
  if [ -n "$passed" ]; then
    if run_gut "$proj" "$passed"; then
      echo "| $name | stages 1..$((current - 1)) | ✅ still passing |" >> "$SUMMARY"
    else
      echo "| $name | stages 1..$((current - 1)) | ❌ REGRESSION: a passed stage broke |" >> "$SUMMARY"
      overall=1
    fi
  fi

  cur="$(tests_for "$proj" "$current" "$current")"
  if [ -n "$cur" ]; then
    if run_gut "$proj" "$cur"; then
      echo "| $name | stage $current (current) | ✅ passes: run check.bat locally to unlock the next stage |" >> "$SUMMARY"
    else
      echo "| $name | stage $current (current) | 🛠️ in progress |" >> "$SUMMARY"
    fi
  fi
  echo "::endgroup::"
done
exit $overall
