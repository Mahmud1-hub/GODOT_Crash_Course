# Stage 2: Score rules 🟢 Easy · 30–45 min · Week 2

## Your task
Write the **rules** for what each crop is worth, as pure code with no nodes. Game rules that live in plain code can be tested, reused, and changed in one place.

## Spec: `res://scripts/score_rules.gd`
```gdscript
class_name ScoreRules
extends RefCounted
```
| Function | Returns |
|---|---|
| `static func crop_points(crop_type: String) -> int` | `"carrot"` → **10**, `"pumpkin"` → **25**, `"golden"` → **100**, anything else → **0** (case-sensitive) |
| `static func is_valid_crop(crop_type: String) -> bool` | `true` only for the three crops above |
| `static func all_crop_types() -> Array[String]` | the three names (any order) |

## Concepts
- **`class_name`**: gives your script a global name, so any other script can write `ScoreRules.crop_points("carrot")`.
- **`static func`**: a function that belongs to the class itself. No object is needed, which suits rules and helpers.
- **`RefCounted`**: a lightweight object with no node and no scene. Godot frees it automatically when nothing uses it.
- **Dictionary vs `match`**: you can solve this with a `match` statement *or* a `const` Dictionary. Try both and decide which is easier to extend. (Pro answer: the Dictionary is **data**, and data-driven code scales. This idea comes back in Module 3.)
- **Static typing** (`: String`, `-> int`): Godot catches mistakes before you run, and typed code runs faster. Use it everywhere.

Read: [GDScript reference: functions, match, dictionaries](https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html) · [Static typing](https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/static_typing.html)

## How it's tested
`tests/test_stage_02_score_rules.gd` calls each function with good and bad input.

<details><summary>💡 Hint 1</summary>

FileSystem dock → right-click `scripts` → **New Script…** → Inherits: `RefCounted`, Path: `res://scripts/score_rules.gd`. Add the `class_name` line at the top.
</details>

<details><summary>💡 Hint 2</summary>

`const POINTS := {"carrot": 10, ...}` then `return POINTS.get(crop_type, 0)`. The second argument of `get()` is the default when the key is missing.
</details>

<details><summary>💡 Hint 3</summary>

`is_valid_crop` → `POINTS.has(crop_type)`. For `all_crop_types`, make a typed array `var out: Array[String] = []`, loop `for key in POINTS:` and `out.append(key)`.
</details>
