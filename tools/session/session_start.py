"""SessionStart hook: prints a compact boot snapshot that Claude Code injects as context.

Goal: every new, resumed, cleared or compacted session knows exactly where the course
stands, using few tokens. It must never crash (a broken hook = no context).
"""
import os
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MAX_STATE_LINES = 30


def sh(*args):
    try:
        return subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:
        return ""


def course_position(today):
    try:
        sys.path.insert(0, str(ROOT / "tools" / "course_builder"))
        import build  # noqa: E402
        seq = build.build_sequence()
        start = seq[0]["start"]
        if today < start:
            return f"Course starts {start:%a %d %b %Y} ({(start - today).days} days). Week 1: SyllabusandOutline/Weeks/W01.md", None
        for w in seq:
            if w["start"] <= today <= w["end"]:
                day = build.DAYS[(today - w["start"]).days]
                where = f"Week {w['n']}" + (f" (M{w['module']}.{w['mweek']})" if w["module"] else "") + f" · {day} · {w['title']}"
                plan = [f"  - {m} min {build.STRATEGIES[s][0]}: " + (build.RES[r]["title"] + " · " if r else "") + t.replace("**", "")
                        for (d, m, s, r, t) in w["plan"] if d == day]
                return where + f" · guide: SyllabusandOutline/Weeks/W{w['n']:02d}.md", plan
        return "Course period is over (after Week 59).", None
    except Exception as e:  # never break the session
        return f"(course position unavailable: {e.__class__.__name__})", None


def main():
    today = date.fromisoformat(os.environ["COURSE_TODAY"]) if os.environ.get("COURSE_TODAY") else date.today()  # override for testing
    out = ["=== GODOT COURSE · SESSION BOOT (auto-injected by SessionStart hook) ===",
           f"Today: {today:%a %Y-%m-%d}",
           "ROLE: you are the ORCHESTRATOR & SUPERVISOR → follow .claude/agents/orchestrator.md (read it before your first delegation)."]
    where, plan = course_position(today)
    out.append("Course: " + where)
    if plan:
        out.append("Today's plan:")
        out += plan

    state = ROOT / "AgentHub" / "COURSE_STATE.md"
    if state.exists():
        lines = [l for l in state.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("<!--")]
        out.append("--- AgentHub/COURSE_STATE.md ---")
        out += lines[:MAX_STATE_LINES]
        if len(lines) > MAX_STATE_LINES:
            out.append(f"  …({len(lines) - MAX_STATE_LINES} more lines in the file)")

    status = sh("git", "status", "--porcelain")
    changed = [l for l in status.splitlines() if l.strip()]
    last = sh("git", "log", "-1", "--format=%h %cr: %s")
    out.append(f"--- Git --- last commit: {last or 'n/a'} · uncommitted: {len(changed)}")
    out += [f"  {l}" for l in changed[:8]]
    if len(changed) > 8:
        out.append(f"  …and {len(changed) - 8} more (Rimon may have worked: consider the end-session routine)")

    raw = [str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / "Sessions").rglob("20*.md")
           if "formatted-by-claude" not in p.read_text(encoding="utf-8", errors="ignore")]
    if raw:
        out.append("Unformatted session logs (run end-session): " + ", ".join(sorted(raw)[-5:]))

    inbox = ROOT / "AgentHub" / "inbox"
    if inbox.exists():
        pending = []
        for f in sorted(inbox.glob("*.md")):
            n = len(re.findall(r"^- \[ \]", f.read_text(encoding="utf-8"), re.M))
            if n:
                pending.append(f"{f.stem}: {n}")
        if pending:
            out.append("Inbox notes pending: " + ", ".join(pending))

    items = ROOT / "Emergencies" / "ACTION_ITEMS.md"
    if items.exists():
        due, owner = [], "?"
        for l in items.read_text(encoding="utf-8").splitlines():
            if l.startswith("## For "):
                owner = l[7:].strip()
            elif l.startswith("| 🔴") or l.startswith("| 🟡"):
                cells = [c.strip() for c in l.strip("|").split("|")]
                due.append(f"  {cells[0]} [{owner}] {re.sub(r'[*`]', '', cells[1])[:80]} · due {cells[2] if len(cells) > 2 else '?'}")
        if due:
            out.append("--- Due (🔴/🟡 from Emergencies/ACTION_ITEMS.md) ---")
            out += due[:10]
    out.append("Token rule: don't re-read files whose content is summarised above unless you need detail.")
    text = "\n".join(out)
    print(text)
    try:  # local copy for Rimon to open; gitignored (changes every session)
        (ROOT / "AgentHub" / "last_boot.md").write_text(
            f"# Last session boot snapshot\n\n```text\n{text}\n```\n", encoding="utf-8")
    except Exception:
        pass


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Windows consoles default to cp1252
    except Exception:
        pass
    try:
        main()
    except Exception as e:
        print(f"=== GODOT COURSE · SESSION BOOT === (snapshot failed: {e}). Read AgentHub/COURSE_STATE.md and CLAUDE.md.")
