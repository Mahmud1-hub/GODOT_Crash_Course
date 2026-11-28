---
name: resource-roles-rule
description: Rimon's rules for Primary/Supplement/Reference resource labels (per week topic, in tools/course_builder/roles_data.py), incl. the paid-resource rule
metadata:
  type: feedback
---

Every scheduled resource use carries a role per week topic: Primary (do first), Supplement (optional, after the primary), Reference (look up). Books may be Primary even when paid; any other paid resource (courses, tools such as Aseprite) may only be a Supplement, shown as "paid, optional". The Primary must be the best FREE option.

**Why:** Rimon asked (2026-11-29) for clearer guidance on what to study first per stage/topic, and added the paid rule the same day.

**How to apply:** When adding or moving a scheduled resource in course_data*.py, also add it to roles_data.py, or the build stops with "has no role". If only a paid non-book could be Primary for a topic, flag it for resource-guardian instead of labelling it Primary. Related: [[course-rebuild]].
