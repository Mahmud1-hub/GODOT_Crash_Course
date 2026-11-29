# Engine: Godot 4.7.2 (portable)

| | |
|---|---|
| Version | **Godot 4.7.2-stable** (official, Standard/GDScript build, win64), released 18 Aug 2026 |
| Source | https://github.com/godotengine/godot/releases/tag/4.7.2-stable, **SHA-512 verified** against the official `SHA512-SUMS.txt` |
| Installed | 2026-11-28 |

## How to use
- **Open the editor:** double-click `Godot_v4.7.2-stable_win64.exe`. In the Project Manager, use **Import** or **Scan** and point it at `E:\GODOT_Crash_Course\Projects\` to see every course project.
- `Godot_v4.7.2-stable_win64_console.exe` does the same but also shows a console window with logs. Use it when debugging crashes, and it's what the automated tests run with.
- Tip: right-click the `.exe` → *Send to → Desktop (create shortcut)*, or pin it to the taskbar.

## Portable ("self-contained") mode
The empty file `_sc_` tells Godot to keep **all editor settings, caches, and export templates in `Engine/editor_data/`** instead of `%APPDATA%`.
Note: games you *run* (not the editor) still keep their save data (`user://`) in `%APPDATA%\Godot\app_userdata\<project name>\`, Godot's standard location.

## Not on GitHub
The binaries are about 180 MB, which is over GitHub's 100 MB file limit, so `Engine/` is git-ignored except this README. To reinstall, download the same version from the link above and recreate the empty `_sc_` file.

## Upgrading
Godot 4.8 was at RC 1 on 27 Nov 2026. When **4.8-stable** is released, Claude will download it next to this one, test the course projects, and switch over. Keep 4.7.2 until then. Always back up (commit) before opening a project in a newer version.

## Pixel-art editor (local only, not in git)
- **Pixelorama v1.2.4** (free, MIT; released 2026-11-03), Windows 64-bit portable zip from the official GitHub release (Orama-Interactive/Pixelorama).
- Installed 2026-11-29 at `Engine/tools/Pixelorama/Pixelorama-Windows-64bit/Pixelorama.exe` (settings stay in the `pixelorama_data` folder next to it, so it's portable). Desktop shortcut: `Pixelorama.lnk`.
- To reinstall: download `Pixelorama-Windows-64bit.zip` from https://github.com/Orama-Interactive/Pixelorama/releases and unzip it here.
