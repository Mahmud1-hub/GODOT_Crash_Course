# M01 Harvest Rush: build a complete arcade game in 15 stages

**What you're building:** a top-down arcade game. You're a farmer, crops pop up around the field, and you grab them before they wilt. Chain pickups for a combo multiplier, dodge crows, and beat the clock and your saved high score. It's small, but it's a *real, finished, exported game*: title screen → play → game over → restart.

**Why this game:** every real game has the same skeleton (input → rules → feedback → state → save), and this is the smallest game that has all of it. You'll use these pieces again in every later module.

## How stages work
1. Read the stage file (`stage_01.md` …): **Your task → Spec → Concepts → Hints**.
2. Build it in Godot.
3. Run **`check.bat`** (double-click, or `.\check.bat` in a terminal). It tests every stage up to your current one.
4. ✅ All green → the next stage **unlocks automatically**. ❌ → read the `[Failed]` lines. They say exactly what's wrong.
5. Stuck for 20 minutes? Open the hints **one at a time**. Still stuck? Ask Claude.

> 🔒 Stages unlock with each week's materials. Released so far: **Stages 1–4**.

| # | Stage | Section | Difficulty | Time | Week |
|---|---|---|---|---|---|
| 1 | Boot: main scene and title | A · Code core | 🟢 Very easy | 15–30 min | W1 |
| 2 | Score rules: what each crop is worth | A · Code core | 🟢 Easy | 30–45 min | W2 |
| 3 | Combo score: multipliers and state | A · Code core | 🟡 Medium | 1–1.5 h | W2 |
| 4 | Round clock: countdown and formatting | A · Code core | 🟡 Medium | 45–60 min | W2 |
| 5 | Player movement: 8 directions, normalized | B · Moving things | 🟡 Medium | 1–1.5 h | W3 |
| 6 | Stay in the field: clamping | B · Moving things | 🟢 Easy | 30 min | W3 |
| 7 | Crop spawner: seeded random and weighted picks | B · Moving things | 🟡 Medium | 1–1.5 h | W3 |
| 8 | Crop scene: Area2D, signals, wilt timer | C · Scenes that talk | 🟡 Medium | 1.5 h | W4 |
| 9 | HUD: score and time on screen | C · Scenes that talk | 🟢 Easy | 45 min | W4 |
| 10 | Wire it up: signals → score → HUD | C · Scenes that talk | 🟡 Medium | 1.5 h | W4 |
| 11 | Game states: title, playing, game over | D · A finished game | 🟡 Medium | 1.5 h | W5 |
| 12 | High score: saving to disk | D · A finished game | 🟡 Medium | 1 h | W5 |
| 13 | Crow hazard: chase steering | D · A finished game | 🔴 Hard | 1.5–2 h | W5 |
| 14 | Juice: sound, tweens, shake (playtest-graded + GIF) | D · A finished game | 🟢 Easy | 1–2 h | W5 |
| 15 | Ship it: Windows export | D · A finished game | 🟢 Easy | 45 min | W5 |

Week 6 is the **exam and project week**: final polish, submission, and the Module 1 final exam.
