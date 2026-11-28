"""Recompute the attendance summary, streaks and week lines from Attendance/Attendance_Register.md.

    python -I tools/session/attendance.py            # update the register in place, print a one-line status
    python -I tools/session/attendance.py --check    # print only, don't write

Rules (Attendance/README.md): P=1, L=0.5, A=0; E and H are not counted.
Attendance % = (P + 0.5·L) / (P + L + A). Streak = consecutive marked days with P or L;
A breaks it, E/H neither break nor extend it, and unmarked future days end the scan.
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REG = ROOT / "Attendance" / "Attendance_Register.md"
ROW = re.compile(r"^\| (\d{4}-\d{2}-\d{2}) \| (\w{3}) \| [^|]* \| [\d.]+ \| ([^|]*)\| ([^|]*)\|")


def pct(c):
    n = c["P"] + c["L"] + c["A"]
    return f"{100 * (c['P'] + 0.5 * c['L']) / n:.1f}%" if n else "n/a"


def main():
    lines = REG.read_text(encoding="utf-8").splitlines()
    module, week = None, None
    overall = dict(P=0, L=0, A=0, E=0, H=0)
    per_mod, weeks, marks = {}, {}, []
    for i, l in enumerate(lines):
        m = re.match(r"^## Module (\d+):", l)
        if m:
            module = int(m.group(1))
        elif l.startswith("## ") and not l.startswith("## Summary"):
            module = None
        w = re.match(r"^### Week (\d+):", l)
        if w:
            week = int(w.group(1))
        r = ROW.match(l)
        if r:
            mark = r.group(4).strip().upper()
            if mark == "H" and r.group(1) > date.today().isoformat():
                mark = ""  # future holidays don't count yet
            weeks.setdefault(week, []).append(mark)
            marks.append((r.group(1), mark))
            if mark in overall:
                overall[mark] += 1
                if module:
                    per_mod.setdefault(module, dict(P=0, L=0, A=0, E=0, H=0))[mark] += 1

    # streaks (chronological, stop at the first unmarked day that isn't H)
    cur = best = run = 0
    for _, mark in marks:
        if mark in ("P", "L"):
            run += 1
            best = max(best, run)
        elif mark == "A":
            run = 0
        elif mark in ("E", "H"):
            continue
        else:
            break
    cur = run

    def row(label, c):
        return f"| {label} | {c['P'] + c['L'] + c['A']} | {c['P']} | {c['L']} | {c['A']} | {c['E']} | {c['H']} | {pct(c)} |"

    out, week_no = [], None
    for l in lines:
        if l.startswith("| **Overall** |"):
            l = row("**Overall**", overall)
        else:
            m = re.match(r"^\| Module (\d+) \|", l)
            if m:
                l = row(f"Module {m.group(1)}", per_mod.get(int(m.group(1)), dict(P=0, L=0, A=0, E=0, H=0)))
        if l.startswith("**Current streak:**"):
            l = f"**Current streak:** {cur} days · **Longest streak:** {best} days"
        w = re.match(r"^### Week (\d+):", l)
        if w:
            week_no = int(w.group(1))
        if re.match(r"^\*\*Week \d+:\*\*", l) and week_no in weeks:
            ms = weeks[week_no]
            if all(ms):
                c = {k: ms.count(k) for k in "PLAEH"}
                l = f"**Week {week_no}:** P {c['P']} · L {c['L']} · A {c['A']} · E {c['E']} · H {c['H']} · attendance {pct(c)}"
            elif any(ms):
                l = f"**Week {week_no}:** _in progress ({sum(1 for x in ms if x)}/7 days marked)_"
        out.append(l)

    status = f"Attendance overall {pct(overall)} (P{overall['P']} L{overall['L']} A{overall['A']} E{overall['E']} H{overall['H']}) · streak {cur} · best {best}"
    if "--check" not in sys.argv:
        REG.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(status)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    main()
