# Resource guardian memory
- Last full audit: 2026-11-28. All 172 RES URLs OK except bot-blocked domains (expected): packtpub.com (403), oreilly.com (403), reddit.com (000). All YouTube IDs resolved with yt-dlp.
- Gotcha: URL lists written by Python on Windows have CRLF, so run `tr -d '\r'` before curl.
- Godot 3-era (concept-only) videos: V_gdq_hitbox (2022), V_gdq_events (2019), V_gdq_turnqueue (2018), V_topielski_turn (2022).
- Watch: Godot 4.8 (RC1 on 2026-11-27). On stable release, check docs/API impact.
- Rejected links from Rimon's notes, with reasons: REVIEWED_NOT_USED in resources_data.py (18).
