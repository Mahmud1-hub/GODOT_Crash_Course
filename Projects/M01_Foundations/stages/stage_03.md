# Stage 3: Combo score 🟡 Medium · 1–1.5 h · Week 2

## Your task
Build the **score keeper**: an object that remembers the total and the current combo. Chaining pickups raises a multiplier, and missing one breaks the combo. This is your first object with **state**: data that changes over time.

## Spec: `res://scripts/score.gd`
```gdscript
class_name Score
extends RefCounted
```
| Member | Behaviour |
|---|---|
| `var total: int = 0` | all points earned so far |
| `var combo: int = 0` | pickups in a row |
| `func multiplier() -> int` | `1 + combo / 5` (integer division), **never above 3** |
| `func collect(points: int) -> int` | earned = `points × multiplier()` (using the multiplier **before** this pickup), add it to `total`, then `combo += 1`, and **return earned**. If `points < 0`: change nothing and return 0 |
| `func break_combo() -> void` | `combo = 0` (total unchanged) |

Example: pickups 1–5 earn ×1. The 6th earns ×2 (combo was 5). From combo 10 onward it's ×3.

## Concepts
- **Objects = data + behaviour.** `Score.new()` creates one; each has its own `total` and `combo`.
- **Integer division**: `7 / 5 == 1` for ints. Godot warns you about it, which is fine here because it's what we want.
- **`mini(a, b)`**: the smaller of two ints, the standard way to cap a value.
- **Order of operations is game design.** "Multiplier before or after increment?" changes how the game feels. The spec pins it down so the tests can check it. Real studios write specs like this.
- **Defensive code**: reject bad input (negative points) instead of corrupting state.

Read: [GDScript basics: classes](https://docs.godotengine.org/en/stable/tutorials/scripting/gdscript/gdscript_basics.html#classes)

<details><summary>💡 Hint 1</summary>

Create the file like Stage 2. Declare the two typed variables at the top of the class.
</details>

<details><summary>💡 Hint 2</summary>

`return mini(1 + combo / 5, 3)`. Better: `const MAX_MULTIPLIER := 3`, with no magic numbers.
</details>

<details><summary>💡 Hint 3</summary>

In `collect`: guard first (`if points < 0: return 0`), then `var earned := points * multiplier()`, then update `total` and `combo`, then `return earned`.
</details>
