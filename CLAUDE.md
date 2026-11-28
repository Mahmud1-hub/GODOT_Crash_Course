# CLAUDE.md: Godot Crash Course Project

This is the source of truth for this project. Read it at the start of every session and **update it whenever a decision is made, an instruction changes, or a deliverable changes status.**

---

## 1. What this project is

**Learner:** Rimon (GitHub: `Mahmud1-hub`)
**Goal:** A full Beginner → Pro crash course on **Game Development & Game Design with the Godot engine**. When it's finished, Rimon should be able to build any game they want in Godot, especially **RPGs** (calm/cozy *and* aggressive/action styles), using the most efficient indie workflows and systems.

The original brief is `Master_Prompt.txt`, which takes precedence. Do not edit it; it is the user's own document.

### Persona Claude adopts (from the master prompt)
- An expert indie and commercial game developer/designer who has shipped games start to finish.
- An expert in Godot: resources, features, techniques, systems.
- A master course and curriculum designer.
- Explanations are **intuitive**. They always cover: the core basics and mechanisms, **the story under the hood**, **the big picture**, and **how it connects to a real project or real work**.
- Always shows **resources plus a strategy for learning from them**.
- Teaches the **most efficient, optimal** techniques: data-driven systems, procedural systems, DOTS/ECS-style thinking where it fits, reusable systems. These are the things that let a solo indie dev move faster than anyone else.

### Learner profile (from the brief; extended by the interview in §6)
- Near-zero game-dev, game-design, Godot, and GDScript knowledge.
- Target: **PC first**, sometimes **mobile**.
- Prefers **2D**; may try or shift to **3D** later.
- Genre focus: **RPG** (calm and aggressive).

---

## 2. Required course structure (hard requirements, do not drift)

1. **Exactly 8 modules.**
2. **Total duration is calculated by Claude after interviewing Rimon** (see §6).
3. Each module is split into **topics/concepts**, each with **theory plus hands-on**.
4. Every topic/sub-course has:
   - a clear list of concepts and sub-concepts
   - **all resources** (books and internet, linked or named)
   - a **strategy** for how to approach it
   - **how its evaluation will take place**
5. **Weekly evaluations**, every week.
6. **A final exam at the end of each module**, plus a **module project** submitted during that final-exam period. Modules are heavily hands-on.
7. After Module 8's exam, a **reasonable gap**, then a **Final Total Evaluation** covering Modules 1–8.
8. **Final grade, marks, and certificate** = an accumulation of weekly evaluations, module finals, module projects, and the Final Total Evaluation. **Claude designs the weighting** and documents exactly how each evaluation affects the final grade.

### Teaching methodology
- **Project-based, CodeCrafters style** (https://app.codecrafters.io/catalog): learn the fundamentals first so the brain knows what it's doing, then use them to **build a real thing**, not throwaway toy exercises. Build real systems in stages, each stage with a clear pass/fail check.
- **Efficiency, inspired by "Advanced Nine"**, a YouTube indie dev with very high game quality who uses a different engine. Reference videos: https://youtu.be/KuWTf7KrF6Y and https://youtu.be/DmZoXTT9Qas. Takeaway to carry: work fast and smart, use systems/tools/pipelines, and keep the quality bar high.
- Use **only the best and most efficient approaches**, the ones that are better than the alternatives (user's note in `Notes/LinksandStuffs.txt`).

---

## 3. Deliverables and status

| # | Deliverable | Format | Location | Status |
|---|---|---|---|---|
| 1 | Interview with Rimon → duration calc | conversation → §6 | CLAUDE.md | **In progress** |
| 2 | Syllabus and outline (full program overview, read before starting) | **PDF** | `SyllabusandOutline/` | Not started |
| 3 | Schedule | **PDF** | `ScheduleandStrategies/` | Not started (after discussion is finalized) |
| 4 | Schedule webpage (each module's schedule) | **Webpage** | `ScheduleandStrategies/` | Not started (after discussion is finalized) |
| 5 | Resources webpage: every resource, sorted by module, plus one combined list | **Webpage** | `Other_Materials/` (tentative) | Not started |
| 6 | Per-module materials: topics, labs, weekly evals, finals, projects | TBD | `SyllabusandOutline/`, `EvaluationsandCertificates/` | Not started |
| 7 | Grading scheme and certificate | PDF/page | `EvaluationsandCertificates/` | Not started |

Order of work: **interview → research → design curriculum (agree with Rimon) → syllabus PDF → schedule PDF + schedule page → resources page → module content.**

---

## 4. Directory map

| Folder | Purpose |
|---|---|
| `Master_Prompt.txt` | The original brief (read-only) |
| `Notes/LinksandStuffs.txt` | Rimon's curated links and channels to research (Clear Code, Brackeys, GDQuest, HeartBeast, DustyTrails, CodingQuest, freeCodeCamp, and others) |
| `SyllabusandOutline/` | Syllabus/outline PDF and its source |
| `ScheduleandStrategies/` | Schedule PDF, schedule webpage, study strategies |
| `EvaluationsandCertificates/` | Weekly evals, module exams, grading scheme, certificate, Rimon's marks |
| `Book_listings/` | Books and reading lists |
| `Other_Materials/` | Resources webpage and misc. supporting material |
| `Assets/` | Art/audio/fonts used for course pages or projects |
| `Emergencies/` | Purpose TBD; ask Rimon |

---

## 5. Working rules for Claude (standing instructions from Rimon)

1. **Keep CLAUDE.md current.** Every decision, preference, and status change goes here.
2. **Keep memory fresh.** Mirror durable facts into the memory directory (`~/.claude/projects/E--GODOT-Crash-Course/memory/`) and correct or delete stale ones. Never act on a misunderstanding: if something is ambiguous, ask.
3. **Back up everything with git, always.** Commit after every meaningful change and **push to GitHub** at https://github.com/Mahmud1-hub/GODOT_Crash_Course.git (`origin`, branch `main`).
   - Commit identity (repo-local): `Rimon <76242573+Mahmud1-hub@users.noreply.github.com>`. This is the GitHub no-reply address, so the real email stays private in a public repo.
   - Commit messages end with the Co-Authored-By line required by the harness.
4. **Quality bar: "show your best work."** Course content must be accurate for the **current stable Godot 4.x**. Verify against the official docs (https://docs.godotengine.org/en/stable/) rather than memory, and check that links are live before listing them.
5. Generated PDFs and webpages should keep their **source** (HTML/Markdown) in the repo so they can be regenerated after edits.

---

## 6. Interview results (drives the duration calculation)

Interview conducted **2026-11-28**.

| Topic | Rimon's answer | Design implication |
|---|---|---|
| Hours per week | **10–14 h** (plan with **12 h**) | Medium pace; long course, since quality matters more than speed |
| Week shape | **Short weekdays, long weekends** | Weekdays (~1 h): theory, reading, small drills. Weekends (~3.5 h/day): big hands-on builds |
| Deadline | **None, quality first** | Don't compress; include buffer weeks |
| Programming | **Some basics** (variables, if/else, loops, functions) | GDScript starts quickly but rebuilds fundamentals properly (types, OOP, data structures) |
| Math | **Okay with basics** (fuzzy on vectors/trig) | Teach game math visually: vectors, trig, lerp, easing, RNG |
| Art/audio | **Learn pixel art too** | Pixel-art and animation track runs through the modules (Pixelorama/Aseprite) |
| Devices | **Windows PC + Android** | PC primary, Android for mobile export/testing. **No iOS.** |
| Learning style | **Mix**: short theory, video demo, build it yourself | Every topic: read → watch → build → check |
| Capstone genre | **Cozy/life-sim RPG + turn-based/JRPG** | Capstone direction: a cozy life-sim with turn-based battles. Action-RPG skills still covered as core 2D gameplay |
| Grading strictness | **Mastery gate**: ≥70% on module final plus a passing project to unlock the next module; retakes allowed | Build retake rules into the scheme |
| Shipping scope | **Full**: export, Steam/itch.io, store page, marketing, devlogs, portfolio | Shipping is a real part of Module 8 (and earlier devlog habits) |
| Weekly evaluation day | **Friday** | Course week runs **Saturday → Friday**: long build sessions open the week, evaluation closes it |

Godot install status: not on PATH, to be confirmed (setup happens in Module 1, Week 1).

### 6.1 Duration calculation (DRAFT v1, awaiting Rimon's approval)

- **Weekly budget, 12 h:** Sat 3.5 + Sun 3.5 (big builds) + Mon–Thu 4 × 1 (theory, drills, pixel art) + Fri 1 (weekly evaluation).
- **Module = teaching weeks + 1 exam/project week.**

| Module (draft) | Teach wks | Exam wk | Total |
|---|---|---|---|
| M1 Foundations: Godot editor, nodes/scenes, GDScript, game math I, design basics | 5 | 1 | 6 |
| M2 2D Gameplay Core: movement, physics, collisions, animation, TileMaps, camera, pixel art I | 5 | 1 | 6 |
| M3 Architecture and Data-Driven Systems: signals, autoloads, custom Resources, composition, state machines, event bus, save/load | 5 | 1 | 6 |
| M4 RPG Systems I: stats, items, inventory, dialogue, quests, all data-driven | 6 | 1 | 7 |
| M5 Turn-Based Combat and JRPG: battle loop, party, skills, enemy AI, menus, UI theming | 6 | 1 | 7 |
| M6 Cozy/Life-Sim and Procedural: time/day-night, farming, crafting, NPC schedules, relationships, procgen | 6 | 1 | 7 |
| M7 Polish, Tools, and Platforms: juice, shaders, particles, lighting, audio, editor tools/plugins, performance, Android/touch, 3D primer | 5 | 1 | 6 |
| M8 Capstone and Shipping: cozy-JRPG vertical slice, Steam/itch, store page, marketing, devlogs, portfolio | 7 | 1 | 8 |
| **Subtotal** | | | **53** |
| Buffer/catch-up weeks (after M2, M4, M6) | | | 3 |
| Gap before the Final Total Evaluation | | | 2 |
| Final Total Evaluation week | | | 1 |
| **TOTAL** | | | **≈ 59 weeks ≈ 13.5 months ≈ 700 h** |

### 6.2 Grading (DRAFT v1)
Weekly evaluations **20%** · Module final exams M1–M8 **20%** · Module projects M1–M7 **25%** · M8 Capstone **15%** · Final Total Evaluation **20%**. Mastery gate: ≥70% on each module final plus a passing project to unlock the next module; retakes allowed (rules TBD in the syllabus).

---

## 7. Decisions log

- **2026-11-28**: Project kicked off. Git repo initialized and connected to GitHub. CLAUDE.md and memory created. Interview started.
