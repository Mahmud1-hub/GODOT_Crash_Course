# Advanced Nine: what to steal (and how, in Godot)

**Source:** two devlogs by **@advancenine** about *Project Tomorrow*, a base-building, terraforming, and tower-defense game made solo over about 20 months alongside a day job and two kids. His earlier game *Night Stones* reached Steam's "Popular Upcoming" list and earned six figures.
- "How To Make A Big Game (Alone)": https://youtu.be/KuWTf7KrF6Y
- "I MADE A Big Game (Alone)": https://youtu.be/DmZoXTT9Qas

He uses **Unity** (DOTS, Burst, Substance, Blender). This page translates each idea into **Godot 4.7** and shows **where it's taught in this course**. Full transcripts are kept locally in `Other_Materials/Transcripts/` (not uploaded; copyright).

---

## The one big idea

> "Building a big game isn't about doing everything. It's about building the right systems so the game can build itself."

This is the philosophy of the whole course. **Don't hand-make content. Build rules, data, and tools that make content for you.**

---

## 12 lessons → Godot → course module

| # | What he does | The principle | How you do it in Godot | Module |
|---|---|---|---|---|
| 1 | Started with "a character running around on a flat plane of boringness" and added **one system at a time** | Grow the game incrementally; there's always a playable build | Staged projects (CodeCrafters style). Every stage leaves the game runnable | All (M1 onward) |
| 2 | Modular terrain pieces that all **snap to one grid** | One grid rules everything: building, placement, pathing | `TileMapLayer`, terrain sets/autotiling, grid ↔ world conversions (`local_to_map` / `map_to_local`) | M2, M6 |
| 3 | **Noise** to hide repeating patterns | A few pieces plus randomness looks like a lot of content | `FastNoiseLite`, `NoiseTexture2D`, seeded `RandomNumberGenerator`, weighted random tiles | M2, M6 |
| 4 | "Got sick of copy and paste," so he made a **click-and-drag editor tool** | If you do it 3 times, build a tool | `@tool` scripts, `EditorPlugin`, custom inspectors, `EditorScript` | M3 (intro), M7 (deep) |
| 5 | Textures **"made of math"** (Substance Designer graphs) and **normal maps** for fake detail | Recipes over hand-painting; lighting adds depth for free | **Shaders** (`CanvasItem`), `GradientTexture2D`, noise textures; **2D normal maps** with `CanvasTexture` + `PointLight2D`/`DirectionalLight2D`; palette-swap shaders | M7 (plus pixel-art track) |
| 6 | **Smart materials**: wear and dirt appear automatically | Variation comes from rules, not repainting | Shader parameters per instance (hue/value shift, wear masks), one sprite giving many variants | M7 |
| 7 | **The world reacts to data**: a black-and-white mask is painted where the player builds, and the terrain shader and grass read it | Gameplay state drives the visuals ("the art responds to gameplay") | Runtime `Image`/`ImageTexture` mask sampled by a shader. Cozy version: **tilled/watered soil, seasons, a village that visibly heals as you help it** | M6, M7 |
| 8 | "**The game isn't scripted, it's simulated.**" Water keeps you alive *and* grows food; you need defenses to protect terraforming | Interlocking loops create emergent gameplay; every system pushes against another | Economy/loop design: resources, time, energy, relationships. Built as **data-driven systems** (custom `Resource`s) talking through **signals** | M3, M4, M6 |
| 9 | Turrets with **distinct strengths and weaknesses** | Counters and trade-offs make choices interesting | **Elemental weaknesses, roles, and skill trade-offs** in a turn-based battle system, all in data tables | M5 |
| 10 | **Object pooling**: bullets and enemies are recycled ("recycling the same 10") | Avoid constant create/destroy costs | Pool nodes (hide/disable and reuse instead of `queue_free()` + `instantiate()`). Godot has no garbage collector for nodes, but instancing and adding to the tree still cost time, so pool anything spawned at high frequency | M7 |
| 11 | **DOTS / shared systems**: one system updates *all* enemies; a **collective brain** computes paths once and everyone follows (a flow field) | Data-oriented design: process many simple things in bulk | Manager nodes looping over packed arrays; `MultiMeshInstance2D` for thousands of sprites; `PhysicsServer2D`/`RenderingServer` (the "servers" optimization); `WorkerThreadPool` for threads; **flow-field / `AStarGrid2D`** pathing computed once and shared | M7 (plus an intro in M3) |
| 12 | **Skip what you can't see**: off-screen battles still simulate but skip animations and effects | Simulate always, render only what's visible | `VisibleOnScreenEnabler2D`/`Notifier2D`, process modes, LOD-style logic | M7 |

### Also worth noting
- **Procedural animation** ("rotate the weapon, let the body react"): `Tween`, `AnimationTree` blend spaces, `Skeleton2D` + IK, code-driven squash and stretch (M2, M7).
- **Juice**: "a ridiculous amount of particles when vegetation grows". Feedback sells the fantasy: `GPUParticles2D`, tweens, screen shake, sound (M7).
- **Playtest to find tedium.** Demo players showed that walking back for resources was boring, so he automated it with drones. *Fun is found by testing, not by guessing.* Playtesting is in every module project rubric from M4 onward.
- **Shipping**: Steam page public early; **wishlists** drive Steam visibility; **reviews** matter most to a solo dev; a **demo** gathers feedback; launch in **Early Access** at a low price. All of this is in M8.
- **Consistency beats intensity**: "trying to make this game just a little bit better every single day," around a job and family. That's why the course tracks **daily attendance**.

---

## What *not* to copy blindly
- **DOTS-level optimization is for thousands of entities.** A cozy or turn-based RPG rarely needs it. Learn it (M7) but don't apply it before you've profiled. First: make it work → make it right → make it fast.
- **Substance/Blender pipelines are 3D tools.** The 2D pixel-art equivalents are shaders, palette swaps, autotiling, and reusable animation rigs.
