# Stage 1: Boot 🟢 Very easy · 15–30 min · Week 1

## Your task
Make the game **start**. When you press **F5**, Godot should open a window showing the title **Harvest Rush**.

## Spec
| Requirement | Exact value |
|---|---|
| Scene file | `res://scenes/main.tscn` |
| Root node | type **Node2D**, named **`Main`** |
| Child node | a **Label** named **`Title`**, a direct child of `Main` |
| Label text | `Harvest Rush` |
| Project's main scene | `res://scenes/main.tscn` (Project Settings → Application → Run → Main Scene) |

Position, font size, and colour are up to you. Make it look nice!

## Concepts (the story under the hood)
- **Node**: the smallest building block. Each node does *one* job (draw a sprite, play a sound, show text…).
- **Scene**: a *tree* of nodes saved as a `.tscn` file. Scenes are Godot's "prefabs": you build a player once and use it everywhere. A whole game is just scenes inside scenes.
- **Main scene**: the scene Godot loads first when the game runs. Every game has an entry point; this is Godot's.
- **`res://`**: the path to your project folder. `res://scenes/main.tscn` is `Projects\M01_Foundations\scenes\main.tscn` on disk.

Read before you build: Godot Docs, [Nodes and Scenes](https://docs.godotengine.org/en/stable/getting_started/step_by_step/nodes_and_scenes.html).

## How it's tested
`tests/test_stage_01_boot.gd` loads your scene and checks the four rows of the spec. Run **`check.bat`**.

<details><summary>💡 Hint 1: where do I start?</summary>

Open Godot → Project Manager → **Scan** → `E:\GODOT_Crash_Course\Projects` → open **M01 Harvest Rush**. In the Scene dock, click **2D Scene**. That creates a root `Node2D`.
</details>

<details><summary>💡 Hint 2: naming and the label</summary>

Double-click the root node's name to rename it to `Main`. With `Main` selected, press **Ctrl+A** (Add Child Node), search **Label**, and add it. Rename it `Title`. In the **Inspector**, type `Harvest Rush` into **Text**.
</details>

<details><summary>💡 Hint 3: saving and setting the main scene</summary>

**Ctrl+S** → navigate into the `scenes` folder → file name `main.tscn` → Save. Then press **F5**. Godot asks for a main scene, so click **Select Current**. Run `check.bat`.
</details>
