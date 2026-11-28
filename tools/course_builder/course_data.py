"""The whole course as data. The Syllabus PDF, Schedule PDF, schedule webpage,
resources webpage and per-week guides are ALL generated from this file
(tools/course_builder/build.py). To change the course, change this file and rebuild.

Plan entry: (day, minutes, strategy, resource_id or None, what exactly)
"""
from datetime import date

START = date(2026, 12, 5)  # Saturday, Week 1 Day 1
DAYS = ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu", "Fri"]
DAY_BUDGET = {"Sat": 210, "Sun": 210, "Mon": 60, "Tue": 60, "Wed": 60, "Thu": 60, "Fri": 60}

STRATEGIES = {
    "READ": ("Deep read", "Read slowly. Run every code snippet in 00_Sandbox. Write 3–5 bullet notes in your own words."),
    "SKIM": ("Skim", "Headings, diagrams and code only. Know what's there so you can come back later."),
    "WATCH": ("Watch", "Watch at 1.25–1.5×, no coding. Pause to write key ideas. Rewind anything you can't explain."),
    "CODE": ("Code-along", "Pause and type every line yourself in 00_Sandbox (never copy-paste), then change one thing to see what breaks."),
    "REBUILD": ("Rebuild from memory", "Close the tutorial and rebuild it from scratch. Peek only when truly stuck. This is the cure for tutorial hell."),
    "BUILD": ("Project stage", "Work on your module project. Read the stage spec, build, run check.bat until green."),
    "DRILL": ("Drill", "Short focused practice. Repetition until it's automatic."),
    "DESIGN": ("Design exercise", "Think on paper or in a doc. Diagrams, tables, one-pagers. No code."),
    "PLAY": ("Playtest / critical play", "Watch someone play (don't explain anything!), or play a game and analyse it. Write observations."),
    "ART": ("Pixel-art practice", "Art track: watch or read a little, then draw. Save sources in Assets/Art/."),
    "WRITE": ("Write", "Devlog, documentation, README or reflection. Clear, short, with a GIF if possible."),
    "EVAL": ("Weekly evaluation", "Friday evaluation with Claude: quiz + practical micro-task + reflection (60 min)."),
    "EXAM": ("Exam", "Timed and closed-tutorial. Official docs are allowed."),
}

# ---------------------------------------------------------------------------
def W(title, big, concepts, plan, stages="", eval_focus=""):
    return dict(kind="teach", title=title, big=big, concepts=concepts, plan=plan,
                stages=stages, eval_focus=eval_focus)


# --- Assessment tiers (approved 2026-11-29): the exam follows what the topic needs -----------------
# Module finals: weights AND exam time follow the module's tier.
EXAM_TIERS = {
    "concept":  dict(name="Concept",  practical=60, written=40, p_time="3 h", w_time="2 h",
                     why="ideas you must truly understand; later modules stand on them"),
    "balanced": dict(name="Balanced", practical=65, written=35, p_time="3.5 h", w_time="1.5 h",
                     why="real theory (algorithms) mixed with hands-on systems"),
    "handson":  dict(name="Hands-on", practical=70, written=30, p_time="4 h", w_time="1 h",
                     why="skills learned by building; written questions are applied"),
}
MODULE_TIER = {1: "concept", 2: "handson", 3: "concept", 4: "handson",
               5: "handson", 6: "balanced", 7: "handson", 8: "handson"}
MODULE_TIER_WHY = {
    1: "GDScript fundamentals, the game loop and vectors underpin everything",
    2: "Movement, animation, tilemaps and combat are learned by building",
    3: "Patterns (State, Command, event bus, data-driven) can be copied without being understood",
    4: "Applies M3's architecture to concrete RPG systems",
    5: "A tested battle engine; formulas are checked in the practical too",
    6: "Procedural-generation algorithms need theory; life-sim systems are hands-on",
    7: "Juice, shaders, tools, profiling and export are practical skills",
    8: "Shipping your own game",
}
# Weekly evaluations: Part A quiz / Part B micro-task / Part C process (%, and minutes of the 60).
EVAL_MIXES = {
    "theory":   dict(name="Theory-leaning",   quiz=50, task=30, process=20, q_min=30, t_min=20),
    "balanced": dict(name="Balanced",         quiz=40, task=40, process=20, q_min=25, t_min=25),
    "handson":  dict(name="Hands-on-leaning", quiz=30, task=50, process=20, q_min=15, t_min=35),
}
# Default mix = share of the week's study minutes that is theory (READ/SKIM/WATCH/DESIGN/WRITE):
# >= 33% → theory, < 20% → hands-on, otherwise balanced. Overrides for weeks whose ideas run deeper
# than their reading time shows (keys are week keys "module.week").
EVAL_THEORY_STRATEGIES = {"READ", "SKIM", "WATCH", "DESIGN", "WRITE"}
EVAL_MIX_THRESHOLDS = (0.33, 0.20)
EVAL_MIX_OVERRIDES = {"1.1": "theory", "3.1": "theory", "3.3": "theory", "3.4": "theory",
                      "4.6": "balanced", "6.5": "theory", "6.6": "balanced"}


def _exam_days(module_no):
    tier = MODULE_TIER[module_no]
    if tier == "concept":
        return [("Mon", 60, "EXAM", None, "**Written exam, part 1** (concepts, code reading, find-the-bug)."),
                ("Tue", 60, "EXAM", None, "**Written exam, part 2** (design question + architecture).")]
    if tier == "balanced":
        return [("Mon", 60, "EXAM", None, "**Written exam** (concepts, algorithm tracing, code reading, find-the-bug)."),
                ("Tue", 30, "EXAM", None, "**Practical exam, part 2** (30 min): fix a seeded bug in a provided project."),
                ("Tue", 30, "EXAM", None, "**Written exam, part 2** (30 min): one design question.")]
    return [("Mon", 60, "EXAM", None, "**Written exam** (applied: code reading, find-the-bug, predict-the-output, one short design question)."),
            ("Tue", 60, "EXAM", None, "**Practical exam, part 2: debug and extend** (1 h): fix seeded bugs in a provided project, then add one small feature.")]


def EXAM_WEEK(module_no, project_name):
    t = EXAM_TIERS[MODULE_TIER[module_no]]
    return dict(kind="exam", title=f"Module {module_no} exam and project week",
                big="Show what you can do. The project proves you can build; the exams prove you understand.",
                concepts=[], stages="Project submission",
                eval_focus=f"Module final ({t['name']} tier: practical {t['practical']}% / written {t['written']}%)",
                plan=[
                    ("Sat", 210, "BUILD", None, f"Final polish of {project_name}. README + GIF + devlog post. **Submission deadline: Saturday 23:59.**"),
                    ("Sun", 180, "EXAM", None, "**Practical exam** (3 h, timed): build a feature from a spec with tests. Docs allowed, tutorials not."),
                    ("Sun", 30, "WRITE", None, "Write down what was hard in the practical while it's fresh."),
                    ] + _exam_days(module_no) + [
                    ("Wed", 60, "WRITE", None, "Review every mistake from the exams. Retake prep if needed."),
                    ("Thu", 60, "WRITE", None, "Module retrospective: what worked, what to change next module."),
                    ("Fri", 60, "EVAL", None, "**Project defense & code review with Claude** → mastery-gate decision (unlock next module)."),
                ])


def BUFFER_WEEK(n, focus):
    return dict(kind="buffer", title=f"Buffer week {n}: catch-up and consolidation",
                big="Real projects slip. Buffer weeks absorb that without breaking the plan. Attendance is marked H (not counted), but use the time well.",
                concepts=[], stages="Catch-up / retakes", eval_focus="(no weekly evaluation)",
                plan=[
                    ("Sat", 210, "BUILD", None, "Catch up on unfinished stages, or take a **retake** if a mastery gate wasn't passed."),
                    ("Sun", 210, "REBUILD", None, focus),
                    ("Mon", 60, "WRITE", None, "Re-read your session logs for the last module; list the 3 weakest topics."),
                    ("Tue", 60, "DRILL", None, "Drill weakest topic #1 (docs + a tiny Sandbox build)."),
                    ("Wed", 60, "DRILL", None, "Drill weakest topic #2."),
                    ("Thu", 60, "ART", "B_pixellogic", "Free art day: redo an old sprite with what you know now."),
                    ("Fri", 60, "WRITE", None, "Devlog post: what you built in the last module (GIF!)."),
                ])

# ---------------------------------------------------------------------------
MODULES = [
# =========================== MODULE 1 ===========================
dict(n=1, code="M01", title="Foundations: Godot, GDScript and a finished game",
 tagline="From zero to a complete, exported arcade game.",
 outcomes=[
   "Explain the game loop and Godot's node/scene architecture (the story under the hood).",
   "Write clean, statically typed GDScript: variables, control flow, functions, arrays, dictionaries, classes.",
   "Use vectors and delta time for frame-rate-independent movement.",
   "Connect scenes with signals; build a HUD; manage game states; save a high score.",
   "Finish and export a complete game for Windows.",
 ],
 project=dict(name="Harvest Rush", folder="Projects/M01_Foundations",
   summary="A top-down arcade game: collect crops before they wilt, chain combos, dodge crows, beat your saved high score. 15 tested stages.",
   stages=["Boot: main scene & title", "Score rules", "Combo score", "Round clock", "Player movement (normalized 8-dir)",
           "Stay in the field (clamp)", "Crop spawner (seeded RNG, weighted picks)", "Crop scene (Area2D, signals, wilt timer)",
           "HUD", "Wire it up (signals → score → HUD)", "Game states", "High score save", "Crow hazard (steering)",
           "Juice (playtest + GIF)", "Ship it: Windows export"]),
 weeks=[
  W("Hello Godot: the engine's mental model",
    "A game engine is a loop that runs about 60 times a second: **read input → update the world → draw it**. Godot organises that world as a **tree of nodes**, and **scenes** are reusable branches of that tree. Hold this picture in your head and everything else is detail.",
    ["The game loop: input → update → render", "The Godot editor: Project Manager, docks, viewport, Inspector, FileSystem, `res://`",
     "Nodes, the scene tree, scenes (`.tscn`) and instancing", "Scripts attach behaviour to nodes",
     "GDScript first steps: variables, types, `print()`, functions, `_ready()`", "Reading the Output panel and error messages",
     "Pixel-art basics: canvas size, palette, readability at 16×16"],
    [("Sat", 15, "READ", "D_keyconcepts", "Whole page."),
     ("Sat", 20, "READ", "D_editor", "Whole page, with 00_Sandbox open. Find every panel it mentions."),
     ("Sat", 45, "READ", "D_stepbystep", "Pages 1–2: *Nodes and Scenes*, *Creating instances*. Do every step."),
     ("Sat", 90, "CODE", "V_brackeys_game", "0:00 → ~0:40 (project setup, player, tilemap). Code along in 00_Sandbox."),
     ("Sat", 40, "DRILL", "I_gdq_app", "Start the app: the first lessons, doing every practice."),
     ("Sun", 45, "CODE", "V_brackeys_game", "~0:40 → end (coins, enemies, score, death)."),
     ("Sun", 30, "REBUILD", None, "In a fresh Sandbox scene, rebuild the coin pickup from memory."),
     ("Sun", 30, "BUILD", None, "**M01 Stage 1: Boot** → run check.bat until green."),
     ("Sun", 60, "READ", "D_stepbystep", "Pages 3–4: *Scripting languages*, *Creating your first script*."),
     ("Sun", 45, "DRILL", "I_gdq_app", "Continue lessons (aim for ⅓ of the app by Sunday)."),
     ("Mon", 60, "CODE", "V_brackeys_gdscript", "0:00 → 0:30. Try every example in Sandbox."),
     ("Tue", 60, "CODE", "V_brackeys_gdscript", "0:30 → end."),
     ("Wed", 15, "READ", "D_philosophy", "Whole page: why Godot works the way it does."),
     ("Wed", 45, "DRILL", "I_gdq_app", "Continue lessons."),
     ("Thu", 10, "WATCH", "V_mm_size", "Whole video."),
     ("Thu", 20, "WATCH", "V_mm_aseprite", "Whole video (Pixelorama users: skim it, since the tools are similar)."),
     ("Thu", 30, "ART", "X_aseprite", "Install Aseprite (or Pixelorama). Draw 3 crop icons at 16×16: carrot, pumpkin, golden. Save to Assets/Art/M01/."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 1."),
    ], stages="Stage 1", eval_focus="Game loop, nodes/scenes/tree, editor, GDScript basics"),

  W("GDScript fundamentals: thinking in code",
    "Code is just **data + decisions + repetition**. Every game rule (score, health, damage) is a variable that changes, an `if` that decides, or a loop that repeats. **Static typing** is your safety net: Godot catches mistakes before the game runs.",
    ["Control flow: `if/elif/else`, `match`", "Loops: `for`, `while`, `range()`", "Arrays (typed `Array[int]`) and Dictionaries",
     "Functions: parameters, return types, defaults; `static func` and `class_name`", "Objects with state: `RefCounted`, methods, `new()`",
     "Constants, enums, string formatting, int vs float maths", "Static typing, warnings and the style guide",
     "Debugging: `print`, breakpoints, stepping, the Debugger panel"],
    [("Sat", 60, "CODE", "V_clear_intro", "Chapters *Coding in Godot* → *Boolean logic* (0:29:48–1:35:10)."),
     ("Sat", 30, "READ", "D_typing", "Whole page. From today, type everything."),
     ("Sat", 120, "BUILD", None, "**Stage 2: Score rules**, then start **Stage 3: Combo score**."),
     ("Sun", 45, "CODE", "V_clear_intro", "Chapters *Working with data* + *Functions* (1:35:10–2:15:47)."),
     ("Sun", 135, "BUILD", None, "Finish **Stage 3**, then **Stage 4: Round clock**."),
     ("Sun", 30, "READ", "D_debug", "Then set a breakpoint inside `Score.collect()` and step through it line by line."),
     ("Mon", 60, "DRILL", "I_gdq_app", "Middle third of the app."),
     ("Tue", 45, "READ", "D_gdscript", "Sections: variables, functions, control flow, arrays, dictionaries, classes."),
     ("Tue", 15, "SKIM", "D_style", "Naming and ordering rules. Follow them from now on."),
     ("Wed", 60, "DRILL", "I_gdq_app", "Final third: finish the app."),
     ("Thu", 15, "WATCH", "V_bjg_start", "Whole video."),
     ("Thu", 45, "ART", "B_pixellogic", "Sections on lines and curves. Redraw your crop icons with clean lines."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 2."),
    ], stages="Stages 2–4", eval_focus="Control flow, collections, functions, classes, typing, debugging"),

  W("The game loop in motion: input, vectors and delta",
    "`_process(delta)` is the heartbeat. **Movement = velocity × delta.** A vector is an arrow: a direction with a length. If you don't normalise diagonal input, your character runs about 41% faster diagonally, because √2 ≈ 1.41.",
    ["`_ready` / `_process` / `_physics_process` and delta time", "Frame-rate independence", "Input Map and `Input.get_vector()`",
     "Vector2: add, scale, length, `normalized()`, `direction_to`, `distance_to`", "CharacterBody2D + `move_and_slide()` (intro)",
     "Clamping positions to an area", "RandomNumberGenerator, seeds, weighted random", "`@export` variables"],
    [("Sat", 30, "READ", "D_process", "Whole page."),
     ("Sat", 40, "READ", "D_vector", "Whole page; draw the diagrams on paper."),
     ("Sat", 60, "WATCH", "V_freya_math", "Chapters *2D Vectors* → *Vector normalization* (1:05:26–1:52:04)."),
     ("Sat", 80, "BUILD", None, "**Stage 5: Player movement.**"),
     ("Sun", 60, "CODE", "V_clear_intro", "*Frogger Game basics* → *Camera* (2:15:47–2:43:44)."),
     ("Sun", 30, "BUILD", None, "**Stage 6: Stay in the field.**"),
     ("Sun", 20, "READ", "D_random", "Whole page."),
     ("Sun", 100, "BUILD", None, "**Stage 7: Crop spawner.**"),
     ("Mon", 60, "CODE", "V_clear_intro", "*Physics and collisions* + *Animations* (2:43:44–3:06:57)."),
     ("Tue", 25, "READ", "D_input", "Whole page."),
     ("Tue", 15, "READ", "D_inputevent", "Whole page."),
     ("Tue", 20, "READ", "D_exports", "Basic exports + ranges."),
     ("Wed", 30, "CODE", "V_clear_intro", "*Delta time* (3:30:07–3:38:41), then re-explain delta to yourself out loud."),
     ("Wed", 30, "DRILL", None, "Vector drills in Sandbox: write 5 tiny typed functions (direction, distance, rotate, reflect, lerp)."),
     ("Thu", 15, "WATCH", "V_adam_what", "Whole video."),
     ("Thu", 45, "ART", None, "The farmer: 16×16, idle frame facing 4 directions."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 3."),
    ], stages="Stages 5–7", eval_focus="Delta time, vectors, input, randomness"),

  W("Scenes that talk: signals, Area2D and UI",
    "Big games are made of many small scenes that **don't know each other**. Signals let a crop shout *\"I was collected!\"* without knowing who's listening. That's the **Observer pattern**, Godot's most important idea. Rule of thumb: **call down, signal up.**",
    ["Instancing scenes from code: `PackedScene`, `instantiate()`, `add_child()`", "Signals: built-in and custom, `connect`, `emit`, parameters",
     "Area2D and collision layers/masks (intro)", "Timer node; `queue_free()` and the node lifecycle", "Groups",
     "CanvasLayer, Label, a simple HUD; Control anchors basics", "Game design basics: core loop, feedback, why games are fun"],
    [("Sat", 40, "READ", "D_stepbystep", "Pages 5–6: *Listening to player input*, *Using signals*."),
     ("Sat", 10, "READ", "D_instances", "Whole page."),
     ("Sat", 10, "READ", "D_groups", "Whole page."),
     ("Sat", 30, "CODE", "V_clear_intro", "*Signals* + *Car spawning* (3:06:57–3:30:07) at 1.25×."),
     ("Sat", 120, "BUILD", None, "**Stage 8: Crop scene.**"),
     ("Sun", 120, "CODE", "D_first2d", "Pages 1–4 (setup → creating the enemy). A complete small game by the Godot team."),
     ("Sun", 90, "BUILD", None, "**Stage 9: HUD**, then start **Stage 10: Wire it up**."),
     ("Mon", 60, "CODE", "D_first2d", "Pages 5–6 (main game scene, HUD)."),
     ("Tue", 60, "CODE", "D_first2d", "Page 7, then add one feature of your own without any tutorial."),
     ("Wed", 60, "BUILD", None, "Finish **Stage 10**."),
     ("Thu", 30, "READ", "B_koster", "First third. Why games are fun: learning patterns."),
     ("Thu", 30, "ART", None, "Crow enemy: 2-frame flap at 16×16."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 4."),
    ], stages="Stages 8–10", eval_focus="Signals, instancing, Area2D, HUD, node lifecycle"),

  W("A complete game: states, saving, feel and shipping",
    "A game isn't finished until it **has a start and an end, remembers something, feels good, and runs outside the editor**. Most beginners stop before these four steps. You won't.",
    ["Game states with an enum state machine; scene changes; pausing", "Saving to `user://` with ConfigFile/FileAccess",
     "Steering: `move_toward` / seek behaviour", "Juice: tweens, screen shake, sound effects", "Exporting for Windows (export templates)",
     "Design: core loop, MDA framework, writing a one-page design doc", "Running your first playtest"],
    [("Sat", 30, "READ", "D_saving", "Whole page."),
     ("Sat", 15, "READ", "D_scenes", "Whole page."),
     ("Sat", 15, "READ", "D_pause", "Whole page."),
     ("Sat", 150, "BUILD", None, "**Stage 11: Game states** + **Stage 12: High score**."),
     ("Sun", 16, "WATCH", "V_juice", "Whole talk. List every trick they use."),
     ("Sun", 30, "CODE", "V_clear_intro", "*Sound* (4:33:55–4:40:46) + *Tweens* (5:26:49–5:35:53)."),
     ("Sun", 120, "BUILD", None, "**Stage 13: Crow hazard** + **Stage 14: Juice**."),
     ("Sun", 20, "READ", "D_export_win", "Whole page (install export templates when it says so)."),
     ("Sun", 24, "BUILD", None, "**Stage 15: Ship it.**"),
     ("Mon", 60, "READ", "B_koster", "Middle third."),
     ("Tue", 15, "WATCH", "V_gmtk_engaged", "Whole video."),
     ("Tue", 45, "DESIGN", None, "One-page design doc for Harvest Rush: core loop, rules, feedback (MDA: mechanics → dynamics → aesthetics)."),
     ("Wed", 60, "PLAY", None, "Playtest: one person plays Harvest Rush, you only watch. Write 5 observations; fix the worst one."),
     ("Thu", 60, "ART", None, "Title-screen logo + 3-frame 'shine' on the golden crop."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 5."),
    ], stages="Stages 11–15", eval_focus="States, saving, export, design vocabulary"),

  EXAM_WEEK(1, "Harvest Rush"),
 ]),

# =========================== MODULE 2 ===========================
dict(n=2, code="M02", title="2D Gameplay Core: movement, animation, worlds and combat",
 tagline="The top-down adventure foundation every 2D RPG stands on.",
 outcomes=[
   "Build responsive top-down movement with acceleration and friction using CharacterBody2D.",
   "Drive animation with AnimationPlayer/AnimationTree and a finite state machine.",
   "Build tile worlds with TileMapLayer, terrains and custom data; set up pixel-perfect cameras.",
   "Implement hitbox/hurtbox combat, health, knockback, i-frames and simple enemy AI.",
   "Structure a game with scene transitions, HUD, pause menu and audio.",
 ],
 project=dict(name="Hearthvale Wilds", folder="Projects/M02_2D_Gameplay_Core",
   summary="A top-down adventure slice: a hero who moves and attacks, a tile world with two connected maps, slimes, hearts HUD and pause menu. The overworld foundation for your capstone.",
   stages=["Movement with acceleration & friction", "Facing direction (4-dir from a vector)", "Player state machine (idle/walk/attack)",
           "Tile world with custom data layers", "Camera limits from the map", "Health component", "Hitbox/Hurtbox damage",
           "Knockback & invincibility frames", "Slime AI (wander/chase FSM)", "Hearts HUD", "Scene transitions & spawn points",
           "Pause menu + playable slice (GIF)"]),
 weeks=[
  W("Physics and movement that feels right",
    "Physics engines move **bodies** and detect **overlaps**. A CharacterBody2D is a body *you* control: you set `velocity`, and `move_and_slide()` handles collisions. Movement *feel* is accelerating toward a target speed (`move_toward`), not snapping to it.",
    ["Body types: Static, Character, Rigid, Area", "Collision shapes, layers and masks", "CharacterBody2D, `velocity`, `move_and_slide()`",
     "Acceleration and friction with `move_toward`", "Dot product: facing and 'is it in front of me?'",
     "Pixel-perfect setup: viewport size, stretch mode, nearest filtering"],
    [("Sat", 40, "READ", "D_physics", "Whole page."),
     ("Sat", 30, "READ", "D_charbody", "Whole page."),
     ("Sat", 30, "READ", "D_multires", "Sections on pixel art and stretch modes."),
     ("Sat", 30, "CODE", "P_michael_aarpg", "**E01** Make a Basic Top Down Character (26 min)."),
     ("Sat", 80, "BUILD", None, "**M02 Stage 1: Movement with acceleration & friction.**"),
     ("Sun", 60, "WATCH", "V_freya_math", "*Dot product use cases* + *Practice* (2:17:08–2:54:21)."),
     ("Sun", 120, "BUILD", None, "**Stage 2: Facing direction.**"),
     ("Sun", 30, "REBUILD", None, "Sandbox: add sprint with stamina, no tutorial."),
     ("Mon", 60, "CODE", "V_fcc_roguelike", "*1.1 Move and aim* + *1.2 The dash* (0:19:53–0:49:58)."),
     ("Tue", 60, "CODE", "V_fcc_roguelike", "*1.3 The frames that make a dodge work* + *1.4 A camera that doesn't fight you* (0:49:58–1:16:17)."),
     ("Wed", 20, "READ", "D_movement2d", "Whole page."),
     ("Wed", 20, "READ", "D_interp", "Whole page: lerp is the secret of smooth motion."),
     ("Wed", 20, "DRILL", None, "Movement-feel lab: try 3 accel/friction/speed settings, record them in a table, pick the best and say why."),
     ("Thu", 15, "WATCH", "V_bjg_sprite", "Whole video."),
     ("Thu", 45, "ART", "T_lospec", "Pick a Lospec palette. Hero 16×16 idle in 4 directions."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 6."),
    ], stages="Stages 1–2", eval_focus="Physics bodies, layers/masks, movement maths"),

  W("Animation and state machines",
    "A character is always in exactly **one state** (idle, walk, attack), and each state decides what happens next. Finite state machines turn messy `if` spaghetti into clean, testable rules. AnimationTree's BlendSpace2D picks the right direction automatically from a vector.",
    ["AnimatedSprite2D vs AnimationPlayer vs AnimationTree", "Sprite sheets and SpriteFrames", "BlendSpace2D for 4/8 directions",
     "Finite state machines: enum-based vs node-based", "`animation_finished`, call-method tracks", "Animation principles: anticipation, follow-through, squash & stretch"],
    [("Sat", 30, "READ", "D_anim2d", "Whole page."),
     ("Sat", 30, "CODE", "P_michael_aarpg", "**E02** Player Idle & Walk Animations."),
     ("Sat", 30, "CODE", "P_michael_aarpg", "**E03** Player State Machine."),
     ("Sat", 120, "BUILD", None, "**Stage 3: Player state machine.**"),
     ("Sun", 40, "READ", "D_animtree", "Whole page."),
     ("Sun", 20, "WATCH", "V_animtree", "Whole video."),
     ("Sun", 40, "CODE", "V_clear_stardew", "*AnimationTree* + *Animation logic* (0:07:30–0:47:27)."),
     ("Sun", 110, "BUILD", None, "Finish **Stage 3**: switch your player to AnimationTree."),
     ("Mon", 10, "WATCH", "V_bitlytic_fsm", "Whole video."),
     ("Mon", 50, "CODE", "P_michael_aarpg", "**E05** Create a Player Attack State."),
     ("Tue", 20, "CODE", "V_clear_intro", "*AnimationPlayer* (5:09:10–5:26:49)."),
     ("Tue", 40, "REBUILD", None, "Add a hurt animation with AnimationPlayer from memory."),
     ("Wed", 30, "READ", "T_saint11", "The animation tutorials (anticipation, smears, squash)."),
     ("Wed", 30, "DRILL", None, "Draw your player FSM on paper: states, transitions, triggers."),
     ("Thu", 60, "ART", "B_pixellogic", "Animation section, then a 4-frame walk cycle (facing down)."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 7."),
    ], stages="Stage 3", eval_focus="Animation systems, FSM design"),

  W("Worlds: tiles, cameras and pixel-perfect rendering",
    "Advanced Nine's first rule: **one grid rules everything**. A TileMapLayer is a grid that draws tiles, collides, and **carries data** (custom data layers), so the world can tell code *\"this tile is water\"*. Cameras frame that world; a few settings make pixel art crisp.",
    ["TileSet atlases; TileMapLayer and multiple layers", "Physics and navigation on tiles", "Terrains (autotiling)", "Custom data layers: data on tiles",
     "Y-sort", "Grid ↔ world: `local_to_map` / `map_to_local`", "Camera2D: follow, smoothing, limits; fixing pixel jitter"],
    [("Sat", 30, "READ", "D_tilemaps", "Whole page."),
     ("Sat", 45, "READ", "D_tilesets", "Whole page (terrains + custom data sections carefully)."),
     ("Sat", 30, "CODE", "P_michael_aarpg", "**E04** Tilemaps & Tilesets."),
     ("Sat", 105, "BUILD", None, "**Stage 4: Tile world with custom data.**"),
     ("Sun", 20, "WATCH", "V_jackie_terrain", "Whole video."),
     ("Sun", 25, "CODE", "V_clear_stardew", "*Autotiling* (1:05:44–1:29:00)."),
     ("Sun", 25, "CODE", "P_michael_aarpg", "**E08** Auto Camera Limits."),
     ("Sun", 10, "WATCH", "V_barry_camera", "Whole video."),
     ("Sun", 130, "BUILD", None, "**Stage 5: Camera limits** + build your first 2-screen map."),
     ("Mon", 60, "CODE", "P_michael_aarpg", "**E48** TileMap → TileMapLayer + **E63** Advanced Tileset Layer Settings."),
     ("Tue", 60, "CODE", "P_michael_aarpg", "**E64** Custom Footstep Audio using Custom Data Layers."),
     ("Wed", 20, "CODE", "V_clear_intro", "*TileMapLayers* (5:35:53–5:53:35)."),
     ("Wed", 40, "DRILL", None, "Grid drill: click a tile and print its cell, its custom data and its 4 neighbours."),
     ("Thu", 26, "WATCH", "V_adam_tiles", "Whole video."),
     ("Thu", 34, "ART", None, "Start a 16×16 grass/dirt terrain tileset."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 8."),
    ], stages="Stages 4–5", eval_focus="Tiles, terrains, custom data, cameras"),

  W("Combat basics: hitboxes, health and enemies",
    "Combat is **overlaps + rules**. A *hitbox* (the sword) overlaps a *hurtbox* (the body), and a **health component** applies the rules. Collision layers act as teams. A good enemy is **readable**: it telegraphs before it attacks.",
    ["Hitbox/Hurtbox with Area2D; layers as teams", "Health as a reusable component (composition preview)", "Damage, knockback, invincibility frames, stun",
     "Enemy AI: wander and chase with a small FSM", "Telegraphing attacks: readable beats hard"],
    [("Sat", 15, "WATCH", "V_gdq_hitbox", "Concept only (Godot 3 syntax)."),
     ("Sat", 35, "CODE", "P_michael_aarpg", "**E06** Hit & Hurt Boxes."),
     ("Sat", 40, "CODE", "V_fcc_roguelike", "*2.1 Something that can be hurt* + *2.2 Who checks whom* (1:16:17–1:44:37)."),
     ("Sat", 120, "BUILD", None, "**Stage 6: Health component** + **Stage 7: Hitbox/Hurtbox.**"),
     ("Sun", 50, "CODE", "P_michael_aarpg", "**E09** Make a Slime Enemy (part I)."),
     ("Sun", 35, "CODE", "P_michael_aarpg", "**E10** Make a Slime Enemy (part II)."),
     ("Sun", 125, "BUILD", None, "**Stage 8: Knockback & i-frames** + **Stage 9: Slime AI.**"),
     ("Mon", 60, "CODE", "V_fcc_roguelike", "*3.1 One enemy, off one script* + *3.2 Telegraphs* (2:55:25–3:31:17)."),
     ("Tue", 40, "CODE", "P_michael_aarpg", "**E11** Player Stun State."),
     ("Tue", 20, "REBUILD", None, "Add a 'dazed' state to your slime from memory."),
     ("Wed", 60, "WATCH", "V_fcc_roguelike", "*2.4 The swing* + *2.5 Make the hit land* (1:54:20–2:55:25)."),
     ("Thu", 40, "WATCH", "V_adam_topdown", "Whole video."),
     ("Thu", 20, "ART", None, "Slime: 4-frame idle bounce."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 9."),
    ], stages="Stages 6–9", eval_focus="Combat architecture, AI FSMs"),

  W("Structure: scenes, HUD, menus and audio",
    "A *game* is more than a level: it's **levels connected** by transitions, **state that survives** between them, a HUD, a pause menu and sound. This week turns your prototype into a game.",
    ["Scene management and fade transitions", "Spawn points and level connections", "Persistent data across scenes (autoload intro)",
     "Hearts HUD", "Pause menu and `process_mode`", "AudioStreamPlayer/2D; audio buses intro", "Game over and restart"],
    [("Sat", 30, "CODE", "P_michael_aarpg", "**E12** Player HUD."),
     ("Sat", 55, "CODE", "P_michael_aarpg", "**E14** Scene Manager."),
     ("Sat", 125, "BUILD", None, "**Stage 10: Hearts HUD** + **Stage 11: Scene transitions.**"),
     ("Sun", 20, "CODE", "P_michael_aarpg", "**E13** Player Spawner."),
     ("Sun", 20, "READ", "D_autoload", "Whole page."),
     ("Sun", 15, "READ", "D_pause", "Re-read."),
     ("Sun", 155, "BUILD", None, "**Stage 12: Pause menu** + polish the full slice; record a GIF."),
     ("Mon", 60, "CODE", "V_clear_intro", "*Level Setup* → *Transitions* (3:48:09–4:33:55)."),
     ("Tue", 40, "CODE", "P_michael_aarpg", "**E28** Music & Audio Manager."),
     ("Tue", 20, "READ", "D_audiobuses", "Whole page."),
     ("Wed", 60, "PLAY", None, "Playtest your slice with one person. Write 5 observations, fix the worst one."),
     ("Thu", 60, "ART", None, "HUD art: hearts (full/half/empty) + a 9-slice panel."),
     ("Fri", 60, "EVAL", None, "Weekly evaluation 10."),
    ], stages="Stages 10–12", eval_focus="Game structure, autoloads, UI, audio"),

  EXAM_WEEK(2, "Hearthvale Wilds"),
 ]),
]

BUFFER_1 = BUFFER_WEEK(1, "Optional practice build in Sandbox: HeartBeast's Heart Platformer (P_heartbeast) or GameDev Tavern's Beat'em Up (P_tavern). Rebuild one mechanic from memory afterwards.")
