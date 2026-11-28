"""Audit every resource URL in tools/course_builder/resources_data.py. Prints only problems.

    python -I tools/resources/link_audit.py            # all resources
    python -I tools/resources/link_audit.py --no-yt    # skip YouTube metadata checks (faster)

- Web pages: HTTP status via curl with a browser User-Agent. Known bot-blocking domains are reported as OK* (expected).
- YouTube videos: yt-dlp metadata (channel | length | upload date). Needs Engine/tools/yt-dlp.exe (local, git-ignored).
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "tools" / "course_builder"))
from resources_data import RES  # noqa: E402

YTDLP = ROOT / "Engine" / "tools" / "yt-dlp.exe"
BOT_BLOCKED = ("packtpub.com", "oreilly.com", "reddit.com", "udemy.com", "classcentral.com", "github.com/Mahmud1-hub/GODOT_Crash_Course/blob/")  # GitHub /blob/ pages 503 for scripts
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}  # a fuller Chrome UA gets 454 from some sites


def check_web(rid, url, retried=False):
    # curl (not urllib): this machine's Python has no CA bundle, while curl uses the OS certificate store.
    try:
        out = subprocess.run(["curl", "-s", "-o", "NUL" if sys.platform == "win32" else "/dev/null", "-L", "-m", "25",
                              "-A", UA["User-Agent"], "-w", "%{http_code}", url], capture_output=True, text=True, timeout=40)
        code = out.stdout.strip() or "000"
    except Exception as e:
        code = f"ERR {e.__class__.__name__}"
    if code == "200":
        return None
    if not retried and not any(d in url for d in BOT_BLOCKED):  # transient (429/454/5xx, rate limits): retry once, later
        import time
        time.sleep(5)
        return check_web(rid, url, retried=True)
    tag = "OK* (bot-blocked domain)" if any(d in url for d in BOT_BLOCKED) else "FAIL"
    return f"{tag:24} {code}  {rid}  {url}"


def check_yt(rid, url):
    try:
        out = subprocess.run([str(YTDLP), "--no-warnings", "--skip-download", "--print", "%(channel)s|%(duration_string)s|%(upload_date)s", url],
                             capture_output=True, text=True, timeout=90)
        line = (out.stdout.strip().splitlines() or [""])[-1]
        if out.returncode != 0 or not line:
            return f"{'FAIL':24} yt-dlp  {rid}  {url}  {out.stderr.strip()[-120:]}"
    except Exception as e:
        return f"{'FAIL':24} yt-dlp  {rid}  {url}  {e}"
    return None


def main():
    skip_yt = "--no-yt" in sys.argv or not YTDLP.exists()
    jobs = []
    for rid, r in RES.items():
        u = r["url"].strip()
        if "youtube.com/watch" in u:
            if not skip_yt:
                jobs.append((check_yt, rid, u))
        elif "youtube.com/" not in u:  # playlists/channels: skipped (stable IDs)
            jobs.append((check_web, rid, u))
    with ThreadPoolExecutor(max_workers=12) as ex:
        results = list(ex.map(lambda j: j[0](j[1], j[2]), jobs))
    problems = [r for r in results if r]
    fails = [p for p in problems if p.startswith("FAIL")]
    for p in problems:
        print(p)
    note = " (YouTube skipped: " + ("--no-yt" if "--no-yt" in sys.argv else "Engine/tools/yt-dlp.exe missing") + ")" if skip_yt else ""
    print(f"Checked {len(jobs)} URLs{note}: {len(fails)} failures, {len(problems) - len(fails)} expected bot-blocks.")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
