"""Resource roles, per week and per topic (approved 2026-11-29).

Every week's resources are grouped by topic (a stage block, a mini-course or a
track such as pixel art). Inside a group, each resource has one role:

  PRIMARY     the main thing to study for that topic. Done first.
  SUPPLEMENT  optional extra practice or another explanation. Done after the primary.
  REFERENCE   look things up when needed. Not read front to back.

Keys: "<module>.<week in module>" for module weeks (e.g. "1.3"), "B1"-"B3" for buffer weeks.
An entry is a resource id ("D_vector": all its uses that week) or "id@Day"
("P_michael_aarpg@Sun": only that day's uses), for when one mini-course serves two
topics in the same week.

Rules that build.py checks:
  - every scheduled resource use in a week is in exactly one group of that week;
  - a Primary is scheduled that week (Tools may be unscheduled: "use this tool");
  - no Supplement is scheduled before the group's first Primary (primary first);
  - only books may be Primary when paid. Any other paid resource (courses, tools)
    can only be a Supplement, shown as "paid, optional" (Rimon, 2026-11-29);
  - unscheduled Supplements and References are optional extras for that topic.
"""


def T(topic, primary=(), supplement=(), reference=()):
    return dict(topic=topic, primary=list(primary), supplement=list(supplement), reference=list(reference))


ROLES = {
    # =========================== MODULE 1 ===========================
    "1.1": [
        T("How Godot works: nodes, scenes and the editor",
          ["D_keyconcepts", "D_editor", "D_stepbystep"], ["D_philosophy"]),
        T("Your first game, coded along",
          ["V_brackeys_game"], ["P_netninja", "V_tutemic_beginner", "K_gdq_2d", "K_gamedevtv_2d"]),
        T("GDScript first steps",
          ["I_gdq_app"], ["V_brackeys_gdscript"], ["D_gdscript"]),
        T("Pixel art: canvas, palette and a first editor",
          ["V_mm_size", "V_mm_aseprite", "X_pixelorama"], ["X_aseprite"], ["A_kenney", "A_itch", "A_oga"]),
    ],
    "1.2": [
        T("GDScript fundamentals: control flow, collections, functions, typing",
          ["V_clear_intro", "D_typing"], ["I_gdq_app", "B_vanhove", "V_codingquests"], ["D_gdscript", "D_style", "C_forum", "C_reddit", "C_tutorials_page"]),
        T("Debugging: breakpoints and stepping", ["D_debug"]),
        T("Pixel art: clean lines", ["V_bjg_start", "B_pixellogic"], [], ["T_saint11"]),
    ],
    "1.3": [
        T("The process loop and delta time", ["D_process"], ["V_clear_intro"], ["T_recipes"]),
        T("Vector maths", ["D_vector"], ["V_freya_math", "T_natureofcode"]),
        T("Randomness: seeds and weighted picks", ["D_random"]),
        T("Input and exported variables", ["D_input"], ["D_inputevent"], ["D_exports"]),
        T("Pixel art: what pixel art is", ["V_adam_what"]),
    ],
    "1.4": [
        T("Signals, instancing and groups",
          ["D_stepbystep", "D_instances", "D_groups"], ["V_clear_intro"]),
        T("A complete small game: Dodge the Creeps",
          ["D_first2d"], ["V_gdq_first2d", "B_bradfield"]),
        T("Game design: why games are fun", ["B_koster"]),
    ],
    "1.5": [
        T("Game states, saving and pausing", ["D_saving", "D_scenes", "D_pause"]),
        T("Juice: tweens, shake and sound", ["V_juice"], ["V_clear_intro", "B_swink"], ["D_tween"]),
        T("Ship it: Windows export", ["D_export_win"], [], ["D_export"]),
        T("Game design: core loop and engagement", ["B_koster"], ["V_gmtk_engaged"]),
    ],
    # =========================== MODULE 2 ===========================
    "2.1": [
        T("Physics bodies and CharacterBody2D movement",
          ["D_physics", "D_charbody"], ["P_michael_aarpg", "V_fcc_roguelike", "V_gdc_rpg"], ["T_recipes"]),
        T("Pixel-perfect project settings", ["D_multires"]),
        T("Facing and the dot product", ["V_freya_math"]),
        T("Smooth motion: acceleration and lerp", ["D_movement2d"], ["D_interp", "V_freya_lerp"]),
        T("Pixel art: sprite workflow and palette", ["V_bjg_sprite"], [], ["T_lospec"]),
    ],
    "2.2": [
        T("Sprite animation and AnimationPlayer", ["D_anim2d"], ["V_clear_intro"]),
        T("Player state machine", ["P_michael_aarpg"], ["V_bitlytic_fsm"]),
        T("AnimationTree and BlendSpace2D", ["D_animtree"], ["V_animtree", "V_clear_stardew"]),
        T("Animation principles", ["T_saint11"]),
        T("Pixel art: a walk cycle", ["B_pixellogic"]),
    ],
    "2.3": [
        T("TileMapLayer, TileSets, terrains and custom data",
          ["D_tilemaps", "D_tilesets"],
          ["P_michael_aarpg@Sat", "V_jackie_terrain", "V_clear_stardew", "P_michael_aarpg@Mon", "P_michael_aarpg@Tue", "V_clear_intro"]),
        T("Camera2D: limits and pixel jitter", ["P_michael_aarpg@Sun"], ["V_barry_camera"]),
        T("Pixel art: tile set art", ["V_adam_tiles"], [], ["A_ninja"]),
    ],
    "2.4": [
        T("Hitboxes, hurtboxes and health",
          ["V_gdq_hitbox", "P_michael_aarpg@Sat"], ["V_fcc_roguelike@Sat", "V_fcc_roguelike@Wed"]),
        T("Enemy AI, stun and telegraphs",
          ["P_michael_aarpg@Sun", "P_michael_aarpg@Tue"], ["V_fcc_roguelike@Mon"]),
        T("Pixel art: top-down tilesets", ["V_adam_topdown"]),
    ],
    "2.5": [
        T("HUD, scene manager and spawn points",
          ["P_michael_aarpg@Sat", "P_michael_aarpg@Sun"], ["V_clear_intro"]),
        T("Autoloads and pausing", ["D_autoload", "D_pause"]),
        T("Audio: players, buses and a music manager", ["P_michael_aarpg@Tue", "D_audiobuses"]),
    ],
    "B1": [
        T("Free art day", ["B_pixellogic"], [], ["T_saint11"]),
        T("Optional practice build (Sunday)", [], ["P_heartbeast", "P_tavern", "P_papermouse"]),
    ],
    # =========================== MODULE 3 ===========================
    "3.1": [
        T("Observer, singletons and the event bus",
          ["T_gpp"], ["D_autoload", "V_gdq_events"], ["T_gdq_library"]),
        T("Scene organisation best practices", ["D_bestpractices"], [], ["D_sceneorg"]),
        T("Interfaces in GDScript", ["V_tutemic_interfaces"]),
        T("Pixel art: colour and the capstone palette", ["B_pixellogic"], [], ["T_lospec"]),
    ],
    "3.2": [
        T("Composition and components",
          ["T_gpp@Sat"], ["V_bitlytic_simpler", "V_fcc_roguelike", "P_michael_aarpg"], ["T_components"]),
        T("Game loop and update method", ["T_gpp@Mon"]),
        T("Choosing the capstone's art style", ["V_adam_styles"]),
    ],
    "3.3": [
        T("Custom Resources and data-driven design",
          ["D_resources"], ["V_bitlytic_resources", "T_gpp", "P_michael_aarpg", "D_exports", "V_clear_stardew"]),
    ],
    "3.4": [
        T("State and Command patterns", ["T_gpp@Sat"], ["P_chronobot", "V_fcc_roguelike"]),
        T("Event queues", ["T_gpp@Mon"]),
    ],
    "3.5": [
        T("Saving and persistent data", ["D_saving"], ["P_michael_aarpg"]),
        T("Testing with GUT", ["V_gut_talk"], [], ["T_gut"]),
        T("Editor tools with @tool", ["D_tool"], ["V_clear_stardew"]),
        T("Git basics", ["T_progit"]),
        T("Pixel art: dithering and anti-aliasing", ["B_pixellogic"]),
    ],
    # =========================== MODULE 4 ===========================
    "4.1": [
        T("Stats, levelling and damage numbers", ["P_michael_aarpg"], ["V_fcc_roguelike"]),
        T("Game design: mechanics and balance", ["B_schell"]),
    ],
    "4.2": [
        T("Items, inventory and equipment", ["P_michael_aarpg"], [], ["D_resources"]),
    ],
    "4.3": [
        T("Control nodes, layout and themes", ["V_clear_ui"], ["D_containers", "D_themes"], ["D_ui"]),
    ],
    "4.4": [
        T("Game design: making talking fun", ["V_gmtk_talking"]),
        T("Dialogue systems", ["P_michael_aarpg"], ["V_hoad_dialogue"]),
    ],
    "4.5": [
        T("Quests and world state", ["P_michael_aarpg"], [], ["T_dustytrails"]),
    ],
    "4.6": [
        T("Shops and shopkeepers", ["P_michael_aarpg"]),
        T("Loot tables and economy", ["D_random"], ["V_fcc_roguelike"]),
    ],
    "B2": [
        T("Free art day", ["B_pixellogic"], [], ["T_saint11"]),
    ],
    # =========================== MODULE 5 ===========================
    "5.1": [
        T("Turn-based design", ["V_dd_turnbased"], ["V_gmtk_timers"]),
        T("Battle architecture: loop, turns and commands",
          ["T_robles_jrpg"], ["V_gdq_turnqueue", "V_topielski_turn", "T_gpp"]),
    ],
    "5.2": [
        T("Damage, elements and status effects", ["T_robles_jrpg"]),
        T("Game design: fair vs interesting balance", ["B_schell"]),
    ],
    "5.3": [
        T("Enemy AI and encounters", ["T_robles_jrpg"]),
    ],
    "5.4": [
        T("Health bars and damage numbers", ["P_devworm_rpg"], ["P_michael_aarpg", "V_queble_tweens"]),
        T("Battle menus and targeting", ["T_robles_jrpg"], ["V_clear_ui"]),
    ],
    "5.5": [
        T("Battle juice: shake, hits and rewards", ["V_juice"], ["P_michael_aarpg@Sat", "V_fcc_roguelike"]),
        T("Particles", ["D_particles"]),
        T("Battle sound effects", ["X_sfxr"], [], ["X_chiptone"]),
        T("Boss phase design", ["P_michael_aarpg@Tue"]),
    ],
    "5.6": [
        T("Integration: a complete JRPG loop", ["T_robles_jrpg"]),
    ],
    # =========================== MODULE 6 ===========================
    "6.1": [
        T("What makes a game cozy", ["V_dd_cozy"]),
        T("Clocks, days and day/night", ["V_clear_stardew"], ["V_rapid_farming@Sat", "V_bitbrain_daynight"]),
        T("The farming player: states, tools and Y-sort", ["V_rapid_farming@Tue", "V_rapid_farming@Wed"]),
    ],
    "6.2": [
        T("Farming: tilling, watering and crops", ["V_clear_stardew"], ["V_rapid_farming"], ["A_sprout"]),
        T("Shader preview: masks for the reactive world", ["D_shader2d"], ["V_clear_shaders"], ["D_shaderlang"]),
    ],
    "6.3": [
        T("Interlocking loops and simulation", ["L_advnine"], ["B_sylvester", "C_advancenine"]),
        T("Crafting and storage", ["V_clear_stardew"], ["V_rapid_farming"]),
    ],
    "6.4": [
        T("Pathfinding: A* and navigation", ["T_redblob_astar", "D_nav2d"], [], ["D_astargrid"]),
        T("NPCs that move: agents and patrols", ["V_rapid_farming"], ["P_michael_aarpg"]),
    ],
    "6.5": [
        T("Noise, seeds and tile generation",
          ["T_redblob_noise"], ["V_jackie_procgen", "V_jackie_procgen2", "T_pcgbook"], ["D_noise"]),
        T("Rooms and floors built in code", ["V_fcc_roguelike"]),
    ],
    "6.6": [
        T("Wave function collapse and room graphs", ["V_watt_wfc"], ["V_fcc_roguelike"], ["T_redblob"]),
        T("Persistent worlds: save-data components", ["V_rapid_farming"]),
    ],
    "B3": [
        T("Free art day", ["B_pixellogic"], [], ["T_saint11"]),
    ],
    # =========================== MODULE 7 ===========================
    "7.1": [
        T("2D shaders", ["D_shader2d", "V_clear_shaders"], ["T_bookofshaders"], ["D_shaderlang", "T_godotshaders"]),
        T("2D lights and normal maps", ["D_lights2d"], ["V_normals"]),
        T("Pixel art: a normal map for your hero", ["X_laigter"]),
    ],
    "7.2": [
        T("Juice, tweens and easing",
          ["V_juice"], ["V_queble_tweens", "V_clear_intro", "B_swink", "V_freya_bezier"], ["D_tween"]),
        T("Audio: buses and a music manager", ["D_audiobuses"], ["P_michael_aarpg"]),
        T("Music: a looping town theme", ["X_beepbox"], [], ["X_lmms", "X_audacity"]),
    ],
    "7.3": [
        T("Editor tools and plugins", ["D_tool", "D_plugins"], ["V_firebelley_tools", "V_octodemy_plugin"]),
        T("Pipelines: the Advanced Nine lessons", ["L_advnine"]),
        T("Reading real Godot code", ["T_demos"]),
    ],
    "7.4": [
        T("Profiling and optimisation", ["D_perf"]),
        T("Object pooling", ["V_deepdive_pool", "V_michael_pool"], ["T_gpp"]),
        T("Data-oriented techniques: servers, MultiMesh, threads",
          ["D_servers", "D_multimesh", "D_threads"], ["L_advnine"]),
    ],
    "7.5": [
        T("Exporting for PC and Android", ["D_export", "D_export_android"], ["V_android"]),
        T("A 3D bridge", ["D_first3d"], ["V_brackeys_3d", "V_tutemic_3darch", "V_fcc_3drpg", "P_borncg"]),
        T("Localisation", ["D_i18n"]),
    ],
    # =========================== MODULE 8 ===========================
    "8.1": [
        T("Marketable hooks and genre", ["T_zukowski"], ["V_zukowski_gdc"]),
        T("Surviving as an indie", ["V_gdc_survive"]),
        T("Design documents and process", ["B_schell"], ["L_advnine"]),
    ],
    "8.4": [
        T("Marketing strategy and wishlists", ["V_codemonkey_steam", "T_zukowski"]),
        T("Capsule art", ["V_capsule"]),
        T("Store pages: itch.io and Steam", ["T_itch"], [], ["T_steamworks"]),
    ],
    "8.5": [
        T("Playtesting", ["B_schell"]),
    ],
    "8.6": [
        T("Release builds", ["D_export_win"]),
        T("Release branches and tags", ["T_progit"]),
    ],
}

ROLE_INFO = {
    "P": ("Primary", "The main thing to study for this topic. Do it first."),
    "S": ("Supplement", "Optional extra practice or another explanation. Do it after the primary."),
    "R": ("Reference", "Look things up when you need them. Don't read front to back."),
}
