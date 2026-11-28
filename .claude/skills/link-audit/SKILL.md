---
name: link-audit
description: "Check every course resource link and YouTube video (script), then propose verified replacements for failures. Used by resource-guardian at each module start or on request."
---

# Link audit (resource-guardian)

1. Run `python -I tools/resources/link_audit.py`. It prints only problems and ends with a summary. Exit 0 means no failures. Add `--no-yt` for a quick web-only pass.
   - It uses curl (this machine's Python has no CA bundle) and `Engine/tools/yt-dlp.exe` (local only). If yt-dlp is missing, download the official exe from github.com/yt-dlp/yt-dlp/releases/latest into `Engine/tools/` and verify it against `SHA2-256SUMS`.
   - `OK*` = known bot-blocking domains (Packt, O'Reilly, Reddit, GitHub `/blob/`). They're fine; don't replace them.
2. For each `FAIL`: re-check once by hand (`curl -s -o /dev/null -L -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64)" -w "%{http_code}" URL`). If it's really dead, find a replacement with the same purpose, Godot 4.x, ideally ≥ 4.3, and verify it (yt-dlp metadata for videos: exact title, channel, length, date).
3. Edit `tools/course_builder/resources_data.py` with the **same ID** (new url, title, by, length, year, note). Run `python -I tools/course_builder/build.py`; it must print `OK:`.
4. Update your memory: audit date, results, new bot-blocked domains. Report the changed IDs. The orchestrator rebuilds the PDFs (course-rebuild) and commits.
