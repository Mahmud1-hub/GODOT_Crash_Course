# Project reference (full detail)

> Moved here from CLAUDE.md on 2026-11-29 to keep the always-loaded context lean. Read the section you need; do not load the whole file by default.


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
   - **Resource-listing rule (Rimon, 2026-11-28): never miss a resource.** For every resource, state **when it's used** (module/week/topic), **how much time** to give it (hours, or which chapters/episodes), the **strategy** (skim, deep read, code along, watch at 1.5×, reference only…), and the **order** to take resources in. This applies to the syllabus PDF, the resources webpage, and every topic page.
   - **how its evaluation will take place**
5. **Weekly evaluations**, every week.
6. **A final exam at the end of each module**, plus a **module project** submitted during that final-exam period. Modules are heavily hands-on.
7. After Module 8's exam, a **reasonable gap**, then a **Final Total Evaluation** covering Modules 1–8.
8. **Final grade, marks, and certificate** = an accumulation of weekly evaluations, module finals, module projects, and the Final Total Evaluation. **Claude designs the weighting** and documents exactly how each evaluation affects the final grade.

### Teaching methodology
- **Project-based, CodeCrafters style** (https://app.codecrafters.io/catalog): learn the fundamentals first so the brain knows what it's doing, then use them to **build a real thing**, not throwaway toy exercises. Build real systems in stages, each stage with a clear pass/fail check.
- **Efficiency, inspired by "Advanced Nine"**, a YouTube indie dev with very high game quality who uses a different engine. Reference videos: https://youtu.be/KuWTf7KrF6Y and https://youtu.be/DmZoXTT9Qas. Takeaway to carry: work fast and smart, use systems/tools/pipelines, and keep the quality bar high.
- Use **only the best and most efficient approaches**, the ones that are better than the alternatives (user's note in `Notes/LinksandStuffs.txt`).

### 2.1 CodeCrafters method: researched 2026-11-28 and ADOPTED
Researched: catalog, homepage, docs ("How challenges work", "Debug test failures"), Redis overview. Stage bodies are login-gated and were not read.

| CodeCrafters does | How this course adopts it (Godot) |
|---|---|
| "Build your own X": rebuild **real** software (Redis, Git, SQLite), "no toy projects" | Every module project is **"Build your own <real game system>"**: dialogue engine, inventory, turn-based battle engine, save system, crop/time system, procgen. Together they build toward the capstone, and **nothing is throwaway** |
| A challenge is a **fixed sequence of stages**, grouped in sections, building incrementally | Each project is split into **numbered stages** grouped into sections. Each stage adds one capability on top of the last |
| Each stage has a **difficulty label** (Very easy / Easy / Medium / Hard) and a **time estimate** | Same labels and estimates on every stage, so Rimon can plan weekday versus weekend work |
| Built to a **real-world spec** (the Redis protocol) | Each stage has a precise **spec**: required behaviour, edge cases, and the reference (Godot docs or genre conventions) |
| **TDD-like**: tests fail first, `git push` runs them, pass/fail in the terminal | **GUT 9.7.1** (chosen: explicit Godot 4.7 support, 0/1 exit codes, pure GDScript). Rimon runs **`check.bat`**, which tests stages 1..current and **auto-unlocks the next stage** (`.course/stage.txt`). **GitHub Actions** (`.github/workflows/stage-tests.yml`) re-runs passed stages on every push as a regression guard, and the current stage is report-only. Data-driven design keeps systems testable |
| Starter repo with scaffolding; stage 1 = uncomment and push | A **starter project per module** in `Projects/Mnn_*` (GUT, `check.bat`, `stages/*.md`, `tests/`). Tests use helpers in `tests/course_test.gd` so a missing file gives a hint, not a crash. **Every new stage test must be verified against a reference solution (kept in scratch, never committed) AND against the empty starter before release** |
| "Hints at the right time"; lightly guided independent study | Stage instructions give **spec + concept links + tiered hints** (nudge → approach → near-solution), **not** copy-paste code |
| Stage gating | **Mastery gate**: pass the stage tests to move on; pass the module final (≥70%, written part ≥50%) to unlock the next module |
| Debug mode; stdout shown in test logs | Teach the Godot debugger, `print` debugging, and the remote scene tree from Module 1 |
| Forum and community code | Godot Forum/Discord, plus **Claude code review** of every submitted stage |

**Deliberate differences:** CodeCrafters assumes proficient developers. Rimon is a beginner, so every stage group is preceded by **fundamentals first** (short theory → video demo → build), which is how Rimon reads the method. Game *feel* (animation, juice, design) can't be unit-tested, so those stages use a **playtest checklist + rubric + a short GIF/video** submission instead.

### 2.2 Advanced Nine: researched from full transcripts (yt-dlp, 2026-11-28)
Full analysis: **`Other_Materials/AdvancedNine_Takeaways.md`** (12 lessons → Godot equivalents → modules). Transcripts are local only in `Other_Materials/Transcripts/` (git-ignored; copyright). Core philosophy, adopted course-wide: **"build the right systems so the game can build itself"**. Grow one system at a time from a playable core; one grid; noise for variety; build editor tools for repeated work; shaders and normal maps over hand-painting; **world visuals driven by gameplay data**; **simulated, not scripted** (interlocking loops); counters/trade-offs; pooling, data-oriented bulk systems, flow fields, and off-screen culling (only when profiling says so); playtest to find tedium; ship with Steam page, wishlists, demo, and reviews; daily consistency. He uses Unity, so always translate to Godot.

### 2.3 Engine version
Current stable is **Godot 4.7.2** (18 Aug 2026), and the docs `stable` branch is 4.7. **4.8 RC 1** came out on 27 Nov 2026. **Decision:** the course targets **Godot 4.7.x (standard, GDScript, not .NET)**. Move to **4.8 once it's stable** and re-check any API differences in the materials.

---

## 3. Deliverables and status

| # | Deliverable | Format | Location | Status |
|---|---|---|---|---|
| 0 | Action tracker | Markdown | `Emergencies/ACTION_ITEMS.md` | **Live**, update every session |
| 1 | Interview with Rimon → duration calc | conversation → §6 | CLAUDE.md | **Done**, approved |
| 1a | Local Godot install, folder structure, session/attendance system | files | `Engine/`, `Projects/`, `Sessions/`, `Attendance/` … | **Done** 2026-11-28 |
| 2 | Syllabus and outline (102 pages) | **PDF** | `SyllabusandOutline/Syllabus.pdf` | **Done** v1.0 (2026-11-28) |
| 3 | Schedule (overview + a 7-day grid per week, 30 pages) | **PDF** | `ScheduleandStrategies/Schedule.pdf` | **Done** v1.0 |
| 4 | Schedule webpage (interactive) | **Webpage** | `ScheduleandStrategies/schedule.html` | **Done** v1.0 |
| 5 | Resources webpage (by module in order of use + combined + reviewed-not-used) | **Webpage** | `Other_Materials/resources.html` | **Done** v1.0 |
| 5a | Week guides W01–W59; book list; course hub | Markdown/HTML | `SyllabusandOutline/Weeks/`, `Book_listings/Books.md`, `index.html` | **Done** v1.0 |
| 6 | Module projects: staged specs + tests | code | `Projects/Mnn_*` | M01 **stages 1–4 released** (W1–W2). **Next: M01 stages 5–7 before Sat 2026-12-19 (W3)**, 8–10 before W4, 11–15 before W5. Later modules: release each starter project before the module starts |
| 7 | Grading scheme | syllabus | syllabus + `EvaluationsandCertificates/` | **Done** (weights, rubrics, gate, retakes, grade bands). Certificate document is made at the end |
| 8 | Hosting the webpages | GitHub Pages | `https://mahmud1-hub.github.io/GODOT_Crash_Course/` | **Waiting on Rimon** to enable Pages (Settings → Pages → `main` / root) |

All course documents are **generated** by `tools/course_builder/` (data: `course_data*.py`, `resources_data.py`). To change the course, edit the data and run `python -I tools/course_builder/build.py --pdf`, then commit. **Never hand-edit generated files.**

---

## 4. Directory map

| Folder | Purpose |
|---|---|
| `Master_Prompt.txt` | The original brief (read-only) |
| `Engine/` | **Godot 4.7.2 portable** (`_sc_` self-contained mode, settings in `Engine/editor_data/`). Binaries are git-ignored (>100 MB); only README is tracked. Headless CLI: `Engine/Godot_v4.7.2-stable_win64_console.exe` |
| `Projects/` | Godot projects: `00_Sandbox` (ungraded playground) plus `M01_…` to `M08_…` (one staged project per module, all in this repo so tests can run on push) |
| `Sessions/YYYY/MM/YYYY-MM-DD.md` | Rimon's daily raw logs (one file per day; `_TEMPLATE.md`). Claude formats them after each session, keeping the raw text verbatim in a `<details>` block, with the marker `<!-- formatted-by-claude -->` |
| `Attendance/` | Bootcamp attendance: `README.md` (policy), `Attendance_Register.md` (all 59 weeks / 413 days prefilled; buffer and gap weeks pre-marked H) |
| `Notes/` | Rimon's own notes. `LinksandStuffs.txt` = curated links and channels to research (Clear Code, Brackeys, GDQuest, HeartBeast, DustyTrails, CodingQuest, freeCodeCamp, and others) |
| `SyllabusandOutline/` | `Syllabus.pdf` (+ `.html` source) and `Weeks/W01–W59.md` week guides |
| `ScheduleandStrategies/` | `schedule.html` (interactive), `Schedule.pdf` (+ `Schedule_print.html`) |
| `EvaluationsandCertificates/` | `Gradebook.md`, `Weekly/`, `Module_Exams/`, `Project_Reviews/`, `Final_Total_Evaluation/`, `Certificates/` |
| `Book_listings/` | `Books.md` (generated: every book, when/how long/how) |
| `Other_Materials/` | `resources.html` (resources webpage), `AdvancedNine_Takeaways.md`; `Transcripts/` is local only |
| `tools/course_builder/` | **Source of truth for course content** (data + generator). See its README |
| `tools/ci/`, `.github/workflows/` | CI: install Godot 4.7.2 on Linux, run stage tests on push |
| `index.html`, `.nojekyll` | Course hub for GitHub Pages |
| `Assets/` | `Art/` (Rimon's pixel art sources), `Audio/`, `Fonts/`, `Third_Party/` (asset packs, **always with license**) |
| `Devlog/` | Public-facing progress posts (devlog habit from M1, for M8 shipping) |
| `Exports/` | Game builds (git-ignored) |
| `.claude/skills/end-session/` | The `/end-session` routine (see §5) |
| `.claude/skills/weekly-evaluation/` | How Claude runs Friday evaluations and module exams (see §5) |
| `Emergencies/` | **Action tracker** (`ACTION_ITEMS.md`): anything needed, due, or left out to complete, for both Rimon and Claude, with very to-the-point guided suggestions. **Keep it current every session.** |

---

## 5. Working rules for Claude (standing instructions from Rimon)

1. **Keep CLAUDE.md current.** Every decision, preference, and status change goes here.
2. **Keep memory fresh.** Mirror durable facts into the memory directory (`~/.claude/projects/E--GODOT-Crash-Course/memory/`) and correct or delete stale ones. Never act on a misunderstanding: if something is ambiguous, ask.
3. **Back up everything with git, always.** Commit after every meaningful change and **push to GitHub** at https://github.com/Mahmud1-hub/GODOT_Crash_Course.git (`origin`, branch `main`).
   - Commit identity (repo-local): `Rimon <76242573+Mahmud1-hub@users.noreply.github.com>`. This is the GitHub no-reply address, so the real email stays private in a public repo.
   - Commit messages end with the Co-Authored-By line required by the harness.
4. **Quality bar: "show your best work."** Course content must be accurate for the **current stable Godot 4.x**. Verify against the official docs (https://docs.godotengine.org/en/stable/) rather than memory, and check that links are live before listing them.
5. Generated PDFs and webpages should keep their **source** (HTML/Markdown) in the repo so they can be regenerated after edits.
6. **After every study session** (Rimon says "session done" or runs `/end-session`), follow `.claude/skills/end-session/SKILL.md`: review all folders → **format Rimon's raw log** (keep the raw text verbatim) → review and test the work → **mark attendance** → update ACTION_ITEMS/Gradebook/CLAUDE.md/memory → **commit and push**.
7. **Attendance** is taken daily, bootcamp style (policy in `Attendance/README.md`): P/L/A/E/H marks; ≥80% overall is required for the certificate. It's a certificate requirement, not a grade weight.
8. **Copyright:** the repo is **public**. Never commit third-party transcripts, paid course material, or book PDFs. Write summaries and links instead.
9. **Evaluations:** when Rimon says "start weekly evaluation" (Fridays) or starts an exam, follow `.claude/skills/weekly-evaluation/SKILL.md`. Never reveal questions in advance. Record results in `EvaluationsandCertificates/` and the Gradebook.
10. **Claude is a mentor, not a ghostwriter:** explain, review and give hints, but don't write Rimon's graded project code. Practical exams are done without AI help.
11. **Release stage materials just in time**, before the week that needs them (see §3 row 6), and keep `Emergencies/ACTION_ITEMS.md` listing what's due next.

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

Godot install: **Godot 4.7.2 is installed in `Engine/`** (portable, SHA-512 verified, 2026-11-28). Rimon will use it from there.

### 6.1 Duration calculation (v1, APPROVED by Rimon 2026-11-28)
**Course start: Saturday 5 December 2026.** Course weeks run Sat → Fri. At 59 weeks the course ends around **mid/late January 2028**; exact dates go in the schedule.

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

### 6.2 Grading (v1, APPROVED 2026-11-28)
Weekly evaluations **20%** · Module final exams M1–M8 **20%** · Module projects M1–M7 **25%** · M8 Capstone **15%** · Final Total Evaluation **20%**. Mastery gate: ≥70% on each module final (written part ≥50%) plus a passing project to unlock the next module; retakes allowed (rules TBD in the syllabus).
**Exam splits (2026-11-29):** module final practical/written by tier: 60/40 M1, M3 (concept) · 65/35 M6 (balanced) · 70/30 M2, M4, M5, M7, M8 (hands-on). Gate also needs ≥ 50% on the written part. Final Total Evaluation 50/35/15 (practical/written/oral). Weekly evals: per-week mix from the week's theory share of study time (≥ 33% → quiz 50/task 30; < 20% → 30/50; else 40/40; process always 20), with overrides in `EVAL_MIX_OVERRIDES`: 13 theory / 15 balanced / 17 hands-on weeks. Exam timetables also differ by tier (hands-on adds a Tue debug-and-extend practical). Net course split ≈ 66% practical, 22% theory, 12% process/oral.

---

## 7. Decisions log

- **2026-11-28**: Project kicked off. Git repo initialized and connected to GitHub. CLAUDE.md and memory created. Interview started.
- **2026-11-28**: First push to GitHub succeeded (`origin/main`).
- **2026-11-28**: Rimon approved the v1 plan (8 modules, ~59 weeks, grading weights). Start date **Sat 5 Dec 2026**.
- **2026-11-28**: `Emergencies/` defined as the action tracker for due and missing items, with guided suggestions.
- **2026-11-28**: CodeCrafters method researched and adopted (§2.1): staged "build your own X" projects with automated tests. Engine target: Godot 4.7.x, moving to 4.8 when stable (§2.3).
- **2026-11-28**: Advanced Nine transcripts fetched with yt-dlp and analysed (§2.2, `Other_Materials/AdvancedNine_Takeaways.md`).
- **2026-11-28**: Godot 4.7.2 installed locally in `Engine/` (portable). Created `Projects/` (Sandbox + M01–M08), `Sessions/`, `Attendance/`, evaluation subfolders, `Assets/` subfolders, `Devlog/`, `Exports/`, and the `/end-session` skill. All course projects live in this one repo, so no separate project repo is needed.
- **2026-11-28**: Rimon's rules: (a) every resource lists when, how long, strategy, and order; (b) after each session Claude reviews folders, formats raw logs, commits, and pushes; (c) daily bootcamp-style attendance.
- **2026-11-28**: Testing framework: **GUT 9.7.1** (over GdUnit4: explicit 4.7 support, simpler). M01 "Harvest Rush" starter released with stages 1–4 (22 tests, verified on the passing, failing and parse-error paths). CI green on GitHub Actions.
- **2026-11-28**: Research: all links in Rimon's notes reviewed (18 rejected with reasons); 172 resources catalogued; YouTube titles, lengths and dates from yt-dlp; Godot 3-era videos labelled "concept only"; chapter timestamps used to assign exact segments to days.
- **2026-11-28**: **Course v1.0 generated**: 59 weeks (5 Dec 2026 → 21 Jan 2028), 632 dated activities, 136 resources scheduled, Syllabus.pdf (102 pp), Schedule.pdf (30 pp), schedule and resources webpages, 59 week guides, book list, full attendance register. Grading details fixed: best 42 of 45 weekly evals count; final retake capped at 80%, project resubmission at 85%; Distinction = ≥ 90 plus ≥ 90% attendance.
- **2026-11-29**: Rimon asked for a more practical exam split. Module finals are now tiered (60/40 concept M1/M3, 65/35 M6, 70/30 hands-on M2/M4/M5/M7/M8) with a ≥ 50% written floor for the gate; Final Total Evaluation 50/35/15.
