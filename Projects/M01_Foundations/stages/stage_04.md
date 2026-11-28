# Stage 4: Round clock 🟡 Medium · 45–60 min · Week 2

## Your task
Every round lasts a fixed time. Build the **countdown clock** and the function that shows it as `MM:SS`.

## Spec: `res://scripts/round_clock.gd`
```gdscript
class_name RoundClock
extends RefCounted
```
| Member | Behaviour |
|---|---|
| `var remaining: float = 0.0` | seconds left |
| `func start(seconds: float) -> void` | sets `remaining` |
| `func tick(delta: float) -> void` | subtracts `delta`, **never below 0** |
| `func is_over() -> bool` | `true` when `remaining` is 0 (a never-started clock is over) |
| `static func format_time(seconds: float) -> String` | `65` → `"01:05"`, `9` → `"00:09"`, `59.2` → `"01:00"` (**round up**), negatives → `"00:00"` |

## Concepts
- **`delta`**: the time since the last frame. Games run at different frame rates, so you count *seconds*, not frames. You'll call `tick(delta)` from `_process(delta)` in Week 3. Read [Idle and physics processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html).
- **`maxf` / `ceili`**: clamp a float, and round a float **up** to an int. Countdown clocks round up so "00:00" only shows when time is truly over.
- **String formatting**: `"%02d:%02d" % [minutes, seconds]`. `%02d` means "integer, at least 2 digits, pad with 0".
- **Separating logic from display**: the clock doesn't know about Labels. A HUD will *ask* it for the text later (Stage 9).

<details><summary>💡 Hint 1</summary>

`tick`: `remaining = maxf(remaining - delta, 0.0)`.
</details>

<details><summary>💡 Hint 2</summary>

`format_time`: first `var s := maxi(ceili(seconds), 0)`. Then minutes = `s / 60`, seconds = `s % 60`.
</details>
