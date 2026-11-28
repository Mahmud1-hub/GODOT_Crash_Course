"""Course builder: generates every course document from the data files.

    python -I tools/course_builder/build.py            # build HTML + Markdown
    python -I tools/course_builder/build.py --pdf      # ...and the PDFs (needs Microsoft Edge)
    python -I tools/course_builder/build.py --attendance   # (re)write the full attendance register if it has no marks yet

Outputs
  SyllabusandOutline/Syllabus.html + Syllabus.pdf
  SyllabusandOutline/Weeks/Wnn.md                    one guide per week
  ScheduleandStrategies/schedule.html                interactive schedule webpage
  ScheduleandStrategies/Schedule_print.html + Schedule.pdf
  Other_Materials/resources.html                     resources webpage
  index.html                                         hub page (GitHub Pages)
"""
import html
import json
import re
import subprocess
import sys
import tempfile
from collections import OrderedDict
from datetime import timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

from course_data import START, DAYS, DAY_BUDGET, STRATEGIES, MODULES as M12, BUFFER_1  # noqa: E402
from course_data import (EXAM_TIERS, MODULE_TIER, MODULE_TIER_WHY, EVAL_MIXES, EVAL_THEORY_STRATEGIES,  # noqa: E402
                         EVAL_MIX_THRESHOLDS, EVAL_MIX_OVERRIDES)
from course_data_m3_m5 import M3, M4, M5, BUFFER_2  # noqa: E402
from course_data_m6_m8 import M6, M7, M8, BUFFER_3, GAP_1, GAP_2, FINAL  # noqa: E402
from resources_data import RES, REVIEWED_NOT_USED  # noqa: E402
from roles_data import ROLES, ROLE_INFO  # noqa: E402

REPO = "https://github.com/Mahmud1-hub/GODOT_Crash_Course"
BLOB = REPO + "/blob/main/"
PAGES = "https://mahmud1-hub.github.io/GODOT_Crash_Course/"
VERSION = "v1.0 (2026-11-28)"
LEARNER = "Rimon"

MODULES = [M12[0], M12[1], M3, M4, M5, M6, M7, M8]
MOD_COLORS = ["#3b7fc4", "#2f9e6e", "#8a5cc7", "#c7843b", "#c4453b", "#4f9a3b", "#2f9fa0", "#b8478f"]

# --------------------------------------------------------------------------- sequence
def build_sequence():
    seq = []
    order = [(MODULES[0], None), (MODULES[1], None), (None, BUFFER_1), (MODULES[2], None), (MODULES[3], None), (None, BUFFER_2),
             (MODULES[4], None), (MODULES[5], None), (None, BUFFER_3), (MODULES[6], None), (MODULES[7], None),
             (None, GAP_1), (None, GAP_2), (None, FINAL)]
    for mod, special in order:
        weeks = mod["weeks"] if mod else [special]
        for i, wk in enumerate(weeks):
            n = len(seq) + 1
            start = START + timedelta(weeks=n - 1)
            seq.append(dict(wk, n=n, start=start, end=start + timedelta(days=6),
                            module=mod["n"] if mod else None, mweek=i + 1 if mod else None))
    # number the weekly evaluations
    k = 0
    for w in seq:
        if w["kind"] == "teach":
            k += 1
            w["eval_no"] = k
            key = f"{w['module']}.{w['mweek']}"
            study = [(m, s) for (d, m, s, r, t) in w["plan"] if s not in ("EVAL", "EXAM")]
            share = sum(m for m, s in study if s in EVAL_THEORY_STRATEGIES) / max(1, sum(m for m, s in study))
            hi, lo = EVAL_MIX_THRESHOLDS
            auto = "theory" if share >= hi else ("handson" if share < lo else "balanced")
            w["eval_mix"] = EVAL_MIX_OVERRIDES.get(key, auto)
            w["theory_share"] = share
            x = EVAL_MIXES[w["eval_mix"]]
            w["plan"] = [(d, m, s, r, (f"**Weekly evaluation {k}** ({x['name']}: quiz {x['quiz']}% · micro-task {x['task']}% · process {x['process']}%): {w['eval_focus']}."
                                        if s == "EVAL" else t)) for (d, m, s, r, t) in w["plan"]]
    unknown = [k for k in EVAL_MIX_OVERRIDES if k not in {f"{w['module']}.{w['mweek']}" for w in seq if w["kind"] == "teach"}]
    if unknown:
        raise SystemExit(f"EVAL_MIX_OVERRIDES has unknown week keys: {unknown}")
    # one display order everywhere (Sat → Fri, stable inside a day), and a stable key for roles_data
    counters = {}
    for w in seq:
        w["plan"] = sorted(w["plan"], key=lambda e: DAYS.index(e[0]) if e[0] in DAYS else 99)
        if w["module"]:
            w["key"] = f"{w['module']}.{w['mweek']}"
        else:
            counters[w["kind"]] = counters.get(w["kind"], 0) + 1
            w["key"] = {"buffer": "B", "gap": "G", "final": "F"}[w["kind"]] + str(counters[w["kind"]])
    return seq


ROLE_FIELDS = {"P": "primary", "S": "supplement", "R": "reference"}


def is_paid(rid):
    return RES[rid]["cost"] != "Free"


def assign_roles(seq):
    """Attach roles_data.ROLES to the weeks: w['groups'] (topic → items in role order) and
    w['roles'][i] = (role code, topic) for every plan entry i. Returns (problems, notes)."""
    problems, notes = [], []
    keys = {w["key"] for w in seq}
    problems += [f"roles: unknown week key {k}" for k in ROLES if k not in keys]
    for w in seq:
        w["groups"], w["roles"] = [], [None] * len(w["plan"])
        tag = f"W{w['n']} ({w['key']})"
        for g in ROLES.get(w["key"], []):
            items = OrderedDict()
            for code, field in ROLE_FIELDS.items():
                for entry in g[field]:
                    rid, _, day = entry.partition("@")
                    if rid not in RES:
                        problems.append(f"{tag} '{g['topic']}': unknown resource {rid}")
                        continue
                    if day and day not in DAYS:
                        problems.append(f"{tag} '{g['topic']}': bad day in {entry}")
                        continue
                    idx = [i for i, e in enumerate(w["plan"]) if e[3] == rid and (not day or e[0] == day)]
                    if day and not idx:
                        problems.append(f"{tag} '{g['topic']}': {rid} is not scheduled on {day}")
                    if code == "P" and not idx and RES[rid]["kind"] != "Tool":
                        problems.append(f"{tag} '{g['topic']}': Primary {rid} is not scheduled this week")
                    if code == "P" and is_paid(rid) and RES[rid]["kind"] != "Book":
                        problems.append(f"{tag} '{g['topic']}': {rid} is paid and not a book, so it can only be a Supplement")
                    for i in idx:
                        if w["roles"][i]:
                            problems.append(f"{tag}: {rid} on {w['plan'][i][0]} is in two groups ('{w['roles'][i][1]}', '{g['topic']}')")
                        w["roles"][i] = (code, g["topic"])
                    it = items.setdefault((rid, code), dict(rid=rid, role=code, idx=[]))
                    it["idx"] = sorted(it["idx"] + idx)
            items = list(items.values())
            firsts = [it["idx"][0] for it in items if it["role"] == "P" and it["idx"]]
            for it in items:
                if it["role"] == "S" and it["idx"] and firsts and it["idx"][0] < min(firsts):
                    problems.append(f"{tag} '{g['topic']}': Supplement {it['rid']} is scheduled before the first Primary")
            if not any(it["role"] == "P" for it in items):
                notes.append(f"{tag} '{g['topic']}' has no Primary")
            items.sort(key=lambda it: ("PSR".index(it["role"]), it["idx"][0] if it["idx"] else 10 ** 6))
            w["groups"].append(dict(topic=g["topic"], items=items))
        for i, e in enumerate(w["plan"]):
            if e[3] and not w["roles"][i]:
                problems.append(f"{tag}: {e[3]} on {e[0]} has no role (add it to roles_data.py)")
    return problems, notes


def validate(seq):
    problems = []
    for w in seq:
        totals = {d: 0 for d in DAYS}
        for (d, m, s, r, t) in w["plan"]:
            if d not in totals:
                problems.append(f"W{w['n']}: bad day {d}")
                continue
            totals[d] += m
            if s not in STRATEGIES:
                problems.append(f"W{w['n']}: unknown strategy {s}")
            if r and r not in RES:
                problems.append(f"W{w['n']}: unknown resource {r}")
        for d in DAYS:
            if totals[d] != DAY_BUDGET[d]:
                problems.append(f"W{w['n']} {d}: {totals[d]} min planned, budget {DAY_BUDGET[d]}")
    assert len(seq) == 59, f"expected 59 weeks, got {len(seq)}"
    return problems

# --------------------------------------------------------------------------- helpers
def esc(s):
    return html.escape(str(s), quote=True)


def md_inline(s):
    """Tiny Markdown subset → HTML: **bold**, *italic*, `code`."""
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?!\w)", r"<em>\1</em>", s)
    return s.replace("\\*", "*")


def md_plain(s):
    return s.replace("\\*", "*")


def fmt_date(d, year=True):
    return d.strftime("%a %d %b %Y") if year else d.strftime("%d %b")


def hm(minutes):
    h, m = divmod(int(minutes), 60)
    return (f"{h} h {m:02d}" if m else f"{h} h") if h else f"{m} min"


def module_of(n):
    return MODULES[n - 1]


def resource_usage(seq):
    """resource id -> list of uses in schedule order."""
    uses = OrderedDict()
    for w in seq:
        for i, (d, m, s, r, t) in enumerate(w["plan"]):
            if r:
                code, topic = w["roles"][i]
                uses.setdefault(r, []).append(dict(week=w["n"], module=w["module"], day=d, minutes=m, strategy=s, detail=md_inline(t),
                                                   date=(w["start"] + timedelta(days=DAYS.index(d))).isoformat(),
                                                   role=code, topic=topic))
    return uses


def role_name(code):
    return ROLE_INFO[code][0]


def rl_tag(code, rid=None):
    """Compact one-letter role tag for the dense printed schedule."""
    paid = "$" if rid and code == "S" and is_paid(rid) else ""
    return f'<span class="pill role role-{code.lower()}" title="{role_name(code)}">{code}{paid}</span>'


def role_pill(code, rid=None):
    paid = " · paid, optional" if rid and code == "S" and is_paid(rid) else ""
    return f'<span class="pill role role-{code.lower()}">{role_name(code)}{paid}</span>'


ROLES_NOTE = ("Every resource is labelled <strong>per topic</strong>, so the same resource can be Primary for one topic and a "
              "Reference for another. Inside each topic: do the <strong>primary</strong> first, then the <strong>supplements</strong> "
              "you want, and keep the <strong>references</strong> open while you build. A supplement that has time in the plan is still the "
              "first thing to skip when you're short of time; never skip a primary. Books can be Primary even when paid; any other "
              "paid resource (a course or a tool) is only ever a Supplement, marked <em>paid, optional</em>.")


def roles_legend_html():
    rows = "".join(f"<tr><td>{role_pill(c)}</td><td>{esc(d)}</td></tr>" for c, (n, d) in ROLE_INFO.items())
    return f'<div class="tablewrap"><table><tbody>{rows}</tbody></table></div><p class="small muted">{ROLES_NOTE}</p>'


def item_when(w, it):
    """'Sat 45 min + Sun 1 h · Deep read' for an item's uses in week w (or how to use an unscheduled one)."""
    if not it["idx"]:
        R = RES[it["rid"]]
        if it["role"] == "P":
            return "free tool: use it in the scheduled practice"
        if it["role"] == "S":
            return f"optional extra, not scheduled ({R['length']})" if R["length"] not in ("-", "reference") else "optional extra, not scheduled"
        return "look things up when needed"
    per_day = OrderedDict()
    hows = []
    for i in it["idx"]:
        d, m, s, _, _ = w["plan"][i]
        per_day[d] = per_day.get(d, 0) + m
        if STRATEGIES[s][0] not in hows:
            hows.append(STRATEGIES[s][0])
    return " + ".join(f"{d} {hm(m)}" for d, m in per_day.items()) + " · " + ", ".join(hows)


def groups_html(w):
    if not w["groups"]:
        return ""
    out = []
    for g in w["groups"]:
        lis = "".join(f'<li>{role_pill(it["role"], it["rid"])} <a href="{esc(RES[it["rid"]]["url"])}">{esc(RES[it["rid"]]["title"])}</a> '
                      f'<span class="muted small">({esc(RES[it["rid"]]["by"])}) · {esc(item_when(w, it))}</span></li>' for it in g["items"])
        out.append(f'<div class="grp"><div class="gt">{esc(g["topic"])}</div><ul class="gl">{lis}</ul></div>')
    return ('<div class="card avoid"><strong>Resources by topic</strong> <span class="muted small">(primary first, then supplements, then references)</span>'
            + "".join(out) + "</div>")


CSS = r"""
:root{--bg:#fbf8f3;--surface:#ffffff;--surface-2:#f4efe7;--text:#1f2328;--muted:#5b6370;--border:#e2dacb;--accent:#2f7d5b;--accent-ink:#ffffff;--warn:#b5562b;--link:#1d6a98;--shadow:0 1px 2px rgba(0,0,0,.06),0 4px 14px rgba(0,0,0,.05)}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#14161a;--surface:#1b1e24;--surface-2:#23272f;--text:#e7e5e2;--muted:#a2a9b4;--border:#343943;--accent:#5cc394;--accent-ink:#0c1a13;--warn:#f0925f;--link:#7cc3ee;--shadow:none}}
:root[data-theme="dark"]{--bg:#14161a;--surface:#1b1e24;--surface-2:#23272f;--text:#e7e5e2;--muted:#a2a9b4;--border:#343943;--accent:#5cc394;--accent-ink:#0c1a13;--warn:#f0925f;--link:#7cc3ee;--shadow:none}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 "Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif}
a{color:var(--link)} code{font-family:Consolas,"Cascadia Mono",Menlo,monospace;font-size:.9em;background:var(--surface-2);padding:.05em .35em;border-radius:4px}
.wrap{max-width:1100px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:2rem;line-height:1.2;margin:.2em 0 .3em} h2{font-size:1.45rem;margin:1.6em 0 .5em} h3{font-size:1.15rem;margin:1.2em 0 .4em}
.muted{color:var(--muted)} .small{font-size:.88rem}
.card{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:16px 18px;box-shadow:var(--shadow);margin:12px 0}
.grid{display:grid;gap:12px} @media(min-width:760px){.grid.cols-2{grid-template-columns:1fr 1fr}.grid.cols-3{grid-template-columns:repeat(3,1fr)}.grid.cols-4{grid-template-columns:repeat(4,1fr)}}
.pill{display:inline-block;padding:.1em .6em;border-radius:999px;font-size:.78rem;font-weight:600;border:1px solid var(--border);background:var(--surface-2);white-space:nowrap}
.mod{color:#fff;border:0}
table{border-collapse:collapse;width:100%} th,td{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid var(--border)} th{font-size:.82rem;text-transform:uppercase;letter-spacing:.03em;color:var(--muted)}
.tablewrap{overflow-x:auto}
.topnav{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;font-size:.95rem;margin-bottom:8px}
.topnav a{text-decoration:none;font-weight:600}
button,.btn{font:inherit;cursor:pointer;border:1px solid var(--border);background:var(--surface);color:var(--text);border-radius:8px;padding:6px 12px}
button.active,.btn.active{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
input[type=search]{font:inherit;padding:8px 12px;border-radius:8px;border:1px solid var(--border);background:var(--surface);color:var(--text);width:100%;max-width:420px}
.stat{font-size:1.6rem;font-weight:700;line-height:1.1}
.role{-webkit-print-color-adjust:exact;print-color-adjust:exact}
.role-p{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.role-s{background:var(--surface);color:var(--link);border-color:var(--link)}
.role-r{background:var(--surface-2);color:var(--muted);border-style:dashed}
.grp{margin:.6em 0 0}.grp .gt{font-weight:700}.gl{margin:.2em 0 0;padding-left:0;list-style:none}.gl li{margin:.3em 0}
"""

PRINT_CSS = r"""
@page{size:A4;margin:16mm 14mm 16mm 14mm}
@media print{:root{--bg:#fff;--surface:#fff;--surface-2:#f4f1ec;--text:#111;--muted:#555;--border:#d9d2c5;--shadow:none} body{font-size:10.5pt} .wrap{max-width:none;padding:0} .noprint{display:none!important} a{color:#14557d;text-decoration:none} .pb{break-before:page} .avoid{break-inside:avoid} h2,h3{break-after:avoid} tr{break-inside:avoid}}
.cover{min-height:250mm;display:flex;flex-direction:column;justify-content:center}
.cover h1{font-size:2.6rem} .toc li{margin:.15em 0}
.plan td:first-child{white-space:nowrap;font-weight:600} .plan td.min{white-space:nowrap;color:var(--muted)}
"""

# --------------------------------------------------------------------------- syllabus
def week_label(w):
    if w["module"]:
        return f"Week {w['n']} · M{w['module']}.{w['mweek']}"
    return f"Week {w['n']}"


def plan_table(w, link=True):
    rows = []
    for i, (d, m, s, r, t) in enumerate(w["plan"]):
        res = ""
        if r:
            R = RES[r]
            title = f'<a href="{esc(R["url"])}">{esc(R["title"])}</a>' if link else esc(R["title"])
            res = f'{role_pill(w["roles"][i][0], r)} {title} <span class="muted small">({esc(R["by"])})</span><br>'
        date = w["start"] + timedelta(days=DAYS.index(d))
        rows.append(f'<tr><td>{d} {date.strftime("%d %b")}</td><td class="min">{hm(m)}</td>'
                    f'<td><span class="pill">{STRATEGIES[s][0]}</span></td><td>{res}{md_inline(t)}</td></tr>')
    return ('<div class="tablewrap"><table class="plan"><thead><tr><th>Day</th><th>Time</th><th>How</th><th>What exactly</th></tr></thead><tbody>'
            + "".join(rows) + "</tbody></table></div>")



def exam_tier_table():
    rows = "".join(
        f'<tr><td>M{n} {esc(next(m["title"] for m in MODULES if m["n"] == n).split(":")[0])}</td>'
        f'<td>{EXAM_TIERS[t]["name"]}</td><td>{EXAM_TIERS[t]["practical"]}% · {EXAM_TIERS[t]["p_time"]}</td>'
        f'<td>{EXAM_TIERS[t]["written"]}% · {EXAM_TIERS[t]["w_time"]}</td><td>{esc(MODULE_TIER_WHY[n])}</td></tr>'
        for n, t in sorted(MODULE_TIER.items()))
    return ('<div class="tablewrap"><table><thead><tr><th>Module</th><th>Tier</th><th>Practical (weight · time)</th>'
            '<th>Written (weight · time)</th><th>Why</th></tr></thead><tbody>' + rows + '</tbody></table></div>')


def eval_mix_table():
    hi, lo = EVAL_MIX_THRESHOLDS
    rule = {"theory": f"theory is &ge; {int(hi*100)}% of the week's study time",
            "balanced": "in between", "handson": f"theory is &lt; {int(lo*100)}% of study time"}
    rows = "".join(f'<tr><td><strong>{x["name"]}</strong></td><td>{x["quiz"]}% · ~{x["q_min"]} min</td>'
                   f'<td>{x["task"]}% · ~{x["t_min"]} min</td><td>{x["process"]}%</td><td>{rule[k]}</td></tr>'
                   for k, x in EVAL_MIXES.items())
    return ('<div class="tablewrap"><table><thead><tr><th>Mix</th><th>A quiz</th><th>B micro-task</th><th>C process</th>'
            '<th>Used when</th></tr></thead><tbody>' + rows + '</tbody></table></div>'
            '<p class="small muted">Theory time = READ, SKIM, WATCH, DESIGN and WRITE activities. A few weeks whose ideas run deeper '
            'than their reading time shows (for example the architecture patterns and procedural generation) are set by hand.</p>')

def grading_html():
    return """
<h2 id="grading">Evaluation, grading and certificate</h2>
<p>Your final grade is an <strong>accumulation</strong> of every evaluation, in five components (approved 2026-11-28):</p>
<div class="tablewrap"><table>
<thead><tr><th>Component</th><th>What</th><th>Count</th><th>Weight</th><th>Each counts</th></tr></thead><tbody>
<tr><td><strong>Weekly evaluations</strong></td><td>Every teaching-week Friday (60 min); quiz/task mix follows the week's topic</td><td>45 (best 42 count)</td><td><strong>20%</strong></td><td>≈ 0.48%</td></tr>
<tr><td><strong>Module final exams</strong></td><td>Practical + written; weights and exam time follow the module's tier: 60/40, 65/35 or 70/30 (see below)</td><td>8</td><td><strong>20%</strong></td><td>2.5%</td></tr>
<tr><td><strong>Module projects</strong></td><td>M1–M7 staged projects</td><td>7</td><td><strong>25%</strong></td><td>≈ 3.57%</td></tr>
<tr><td><strong>Capstone</strong></td><td>M8 vertical slice, shipped</td><td>1</td><td><strong>15%</strong></td><td>15%</td></tr>
<tr><td><strong>Final Total Evaluation</strong></td><td>Week 59: practical 50% + written 35% + oral 15%</td><td>1</td><td><strong>20%</strong></td><td>20%</td></tr>
</tbody></table></div>
<p class="card"><strong>Final grade</strong> = 0.20 × (average of your best 42 weekly scores) + 0.20 × (average of 8 module finals) + 0.25 × (average of 7 projects) + 0.15 × capstone + 0.20 × Final Total Evaluation. Every score is out of 100.</p>

<h3>Weekly evaluation (every Friday, 60 min)</h3>
<ul><li><strong>Part A, concept quiz</strong>: multiple choice, short answer, "predict the output", "find the bug".</li>
<li><strong>Part B, practical micro-task</strong>: a tiny GDScript/Godot task with automated tests.</li>
<li><strong>Part C, process (always 20%)</strong>: stages done on time, session-log quality, attendance that week.</li></ul>
<p><strong>The A/B mix changes with the week's topic</strong>, so the evaluation tests what that week actually needed. Each week guide and the schedule show its mix.</p>
""" + eval_mix_table() + """
<p>Claude runs the evaluation in session when you say <em>"start weekly evaluation"</em>, grades it, and records it in <code>EvaluationsandCertificates/Weekly/</code> and the Gradebook. <strong>Your 3 lowest weekly scores are dropped</strong> (life happens). Weekly evaluations can't be retaken.</p>

<h3>Module final (exam week)</h3>
<ul><li><strong>Practical exam</strong>: Sunday, 3 h timed: build a feature from a spec with tests. Hands-on and balanced modules add a Tuesday <em>debug-and-extend</em> part (fix seeded bugs in a provided project, then add a small feature). Official docs allowed; tutorials and AI help are not.</li>
<li><strong>Written exam</strong>: Monday (and Tuesday in concept modules): concepts, code reading, find-the-bug, one design question.</li></ul>
<p>The split depends on the module (approved 2026-11-29). Modules built on ideas you must truly understand keep more theory. Modules about building features weigh hands-on work more. In hands-on modules the written papers lean on applied questions (code reading, find-the-bug, predict-the-output) rather than definitions.</p>
""" + exam_tier_table() + """
<p class="card"><strong>Theory floor:</strong> whatever the split, you need <strong>at least 50% on the written part</strong> to pass a module's mastery gate, so theory can't be skipped.</p>

<h3>Module project rubric (submitted Saturday of exam week, 23:59)</h3>
<div class="tablewrap"><table><thead><tr><th>Criterion</th><th>Weight</th><th>How it's judged</th></tr></thead><tbody>
<tr><td>Automated stage tests</td><td>40%</td><td>% of required stage tests passing (<code>check.bat</code> / GitHub Actions)</td></tr>
<tr><td>Code quality</td><td>20%</td><td>Static typing, structure, naming, no duplication, follows the style guide, sensible architecture</td></tr>
<tr><td>Game feel and design</td><td>20%</td><td>Playtest checklist + GIF/video. Does it feel good? Is it readable?</td></tr>
<tr><td>Documentation and process</td><td>20%</td><td>README, devlog post, session logs, stage progress over time</td></tr>
</tbody></table></div>

<h3>Mastery gate, retakes and late work</h3>
<ul><li><strong>Gate:</strong> to unlock the next module you need <strong>≥ 70% on the module final</strong> (with ≥ 50% on its written part) and a <strong>passing project</strong> (all required stage tests green and rubric ≥ 70%).</li>
<li><strong>Retake (final exam):</strong> one retake, inside the next buffer week or within 7 days. The higher score counts, <strong>capped at 80%</strong>.</li>
<li><strong>Resubmission (project):</strong> one resubmission within 7 days, <strong>capped at 85%</strong>.</li>
<li><strong>Late project:</strong> −10% per day, up to 3 days; after that it counts as a resubmission.</li>
<li>If a gate still isn't passed, the next module starts anyway, but the gate must be cleared before that module's exam (no silent gaps).</li></ul>

<h3>Final Total Evaluation (Week 59, after a 2-week gap)</h3>
<ul><li><strong>Practical (50%)</strong>: two 3.5 h sessions (Sat + Sun) building and extending a small RPG feature set from a spec.</li>
<li><strong>Written (35%)</strong>: three 1 h papers: M1–M3 (14 points, the concept-heavy modules weigh most), M4–M6 (11), M7–M8 + a design essay (10).</li>
<li><strong>Oral defence (15%)</strong>: walk Claude through your capstone code and design decisions.</li></ul>

<h3>Grades and certificate</h3>
<div class="tablewrap"><table><thead><tr><th>Final grade</th><th>Result</th></tr></thead><tbody>
<tr><td>90–100</td><td><strong>A+, Distinction</strong> (also requires ≥ 90% attendance)</td></tr>
<tr><td>85–89</td><td><strong>A</strong></td></tr><tr><td>80–84</td><td><strong>A−</strong></td></tr><tr><td>75–79</td><td><strong>B</strong></td></tr>
<tr><td>70–74</td><td><strong>C, Pass</strong></td></tr><tr><td>&lt; 70</td><td>Not yet: retake plan, no certificate yet</td></tr></tbody></table></div>
<p><strong>Certificate requirements:</strong> final grade ≥ 70, all 8 mastery gates cleared, capstone released, and <strong>≥ 80% attendance</strong>. The certificate shows the grade, each module's result, attendance % and longest streak.</p>
"""


def method_html():
    rows = "".join(f"<tr><td><span class='pill'>{v[0]}</span></td><td>{esc(v[1])}</td></tr>" for k, v in STRATEGIES.items())
    return f"""
<h2 id="method">How this course teaches</h2>
<div class="grid cols-2">
<div class="card"><h3>1 · Fundamentals first, then build something real (CodeCrafters)</h3>
<p>Every topic follows <strong>read → watch → build → check</strong>. Every module project is a <strong>"build your own &lt;real game system&gt;"</strong>, split into numbered <strong>stages</strong> with a difficulty label, a time estimate, a precise spec, concept links and hints that go from a nudge to an approach to a near-solution. <code>check.bat</code> runs <strong>automated tests</strong> and unlocks the next stage when you pass, and every <code>git push</code> re-runs your passed stages on GitHub. Nothing is throwaway: Modules 3–7 build the systems your capstone reuses.</p></div>
<div class="card"><h3>2 · Systems, not hand-work (Advanced Nine)</h3>
<p>"Build the right systems so the game can build itself." One grid, data-driven content (custom Resources), editor tools for repeated work, shaders instead of hand-painting, worlds that react to gameplay data, interlocking simulated loops, and pooling and bulk systems when profiling says so. Plus playtesting, early marketing and daily consistency. See <a href="{BLOB}Other_Materials/AdvancedNine_Takeaways.md">the 12 lessons</a>.</p></div>
</div>
<h3>Your week (12 h, Saturday → Friday)</h3>
<div class="tablewrap"><table><thead><tr><th>Day</th><th>Time</th><th>Purpose</th></tr></thead><tbody>
<tr><td>Saturday</td><td>3.5 h</td><td>Theory for the week, then the big build block</td></tr>
<tr><td>Sunday</td><td>3.5 h</td><td>Code-alongs + project stages</td></tr>
<tr><td>Mon–Wed</td><td>1 h each</td><td>Short theory, videos, drills, design</td></tr>
<tr><td>Thursday</td><td>1 h</td><td>Pixel-art track (art for your own projects)</td></tr>
<tr><td>Friday</td><td>1 h</td><td>Weekly evaluation</td></tr></tbody></table></div>
<h3>Strategy legend (the "How" column)</h3>
<div class="tablewrap"><table><tbody>{rows}</tbody></table></div>
<h3 id="roles">Resource roles legend (Primary, Supplement, Reference)</h3>
{roles_legend_html()}
<h3>Study rules that make the difference</h3>
<ul>
<li><strong>Type, never paste.</strong> Copy-paste is allowed only in <code>00_Sandbox</code>.</li>
<li><strong>The 20-minute rule.</strong> Stuck for 20 minutes? Open hint 1. Another 20? Hint 2. Then ask Claude. Struggle is learning; endless struggle is waste.</li>
<li><strong>Rebuild from memory</strong> after every code-along. If you can't, you didn't learn it yet.</li>
<li><strong>Explain it to learn it</strong> (the Feynman technique): your session log should explain the week's big idea in your own words.</li>
<li><strong>Claude is a mentor, not a ghostwriter.</strong> Ask Claude to explain, review and hint, but don't ask it to write graded code. Practical exams are done without AI help.</li>
<li><strong>Log every session</strong> (2 minutes) and say <em>"session done"</em>. Claude formats the log, marks attendance and backs everything up.</li>
</ul>"""


def build_syllabus(seq, usage):
    total_h = sum(m for w in seq for (_, m, _, _, _) in w["plan"]) / 60
    mods_rows = ""
    for mod in MODULES:
        ws = [w for w in seq if w["module"] == mod["n"]]
        mods_rows += (f'<tr><td><span class="pill mod" style="background:{MOD_COLORS[mod["n"]-1]}">M{mod["n"]}</span></td>'
                      f'<td><strong>{esc(mod["title"])}</strong><br><span class="muted small">{esc(mod["tagline"])}</span></td>'
                      f'<td>W{ws[0]["n"]}–W{ws[-1]["n"]}<br><span class="small muted">{fmt_date(ws[0]["start"], False)} – {fmt_date(ws[-1]["end"])}</span></td>'
                      f'<td>{esc(mod["project"]["name"])}</td></tr>')
    specials = "".join(f'<tr><td><span class="pill">{"Buffer" if w["kind"]=="buffer" else ("Gap" if w["kind"]=="gap" else "FINAL")}</span></td>'
                       f'<td>{esc(w["title"])}</td><td>W{w["n"]}<br><span class="small muted">{fmt_date(w["start"], False)} – {fmt_date(w["end"])}</span></td><td>-</td></tr>'
                       for w in seq if w["kind"] in ("buffer", "gap", "final"))

    body = [f"""<section class="cover">
<p class="muted">{esc(VERSION)} · Learner: <strong>{LEARNER}</strong></p>
<h1>Godot Game Development and Design<br>Beginner → Pro</h1>
<p style="font-size:1.25rem">An 8-module, project-based crash course for making <strong>2D RPGs</strong> (cozy and action) in <strong>Godot 4.7</strong>, for PC and Android.</p>
<div class="grid cols-4" style="margin-top:18px">
<div class="card"><div class="stat">59</div><div class="muted">weeks</div></div>
<div class="card"><div class="stat">≈{total_h:.0f} h</div><div class="muted">planned study</div></div>
<div class="card"><div class="stat">8 + 1</div><div class="muted">projects + capstone</div></div>
<div class="card"><div class="stat">{len(usage)}</div><div class="muted">resources scheduled</div></div></div>
<p><strong>Starts</strong> {fmt_date(seq[0]["start"])} · <strong>Ends</strong> {fmt_date(seq[-1]["end"])}</p>
<p class="muted small">Interactive schedule: <a href="{PAGES}ScheduleandStrategies/schedule.html">schedule page</a> · All resources: <a href="{PAGES}Other_Materials/resources.html">resources page</a> · Source: <a href="{REPO}">{REPO}</a></p>
</section>""",
            '<section class="pb"><h2>Contents</h2><ol class="toc"><li><a href="#glance">The programme at a glance</a></li><li><a href="#method">How this course teaches</a></li>'
            '<li><a href="#grading">Evaluation, grading and certificate</a></li><li><a href="#setup">Setup and tools</a></li>'
            + "".join(f'<li><a href="#m{m["n"]}">Module {m["n"]}: {esc(m["title"])}</a></li>' for m in MODULES)
            + '<li><a href="#final">Buffer weeks, the gap and the Final Total Evaluation</a></li><li><a href="#resources">Resources</a></li></ol></section>',
            f"""<section class="pb"><h2 id="glance">The programme at a glance</h2>
<p>Designed from your interview (2026-11-28): 10–14 h/week (planned at <strong>12 h</strong>), short weekdays and long weekends, no deadline (quality first), some coding basics, okay maths, <strong>pixel art included</strong>, Windows PC + Android, mixed learning style, capstone = <strong>cozy life-sim + turn-based JRPG</strong>, mastery-gate grading, full shipping scope, Friday evaluations.</p>
<div class="tablewrap"><table><thead><tr><th></th><th>Module</th><th>Weeks</th><th>Project</th></tr></thead><tbody>{mods_rows}{specials}</tbody></table></div>
<p class="small muted">Each module ends with an exam-and-project week. Buffer weeks (after M2, M4, M6) absorb slips and retakes. The two-week gap before the Final Total Evaluation is for rest and spaced review.</p>
<h3>Where you'll be at the end</h3>
<p>You'll be able to design and build complete 2D games in Godot, especially RPGs. You'll architect them with data-driven, reusable systems, make your own pixel art, make them feel great, profile them, ship them to Windows and Android, and market them. You'll have <strong>8 finished projects</strong>, a <strong>released capstone</strong>, a devlog and a portfolio.</p></section>""",
            f'<section class="pb">{method_html()}</section>',
            f'<section class="pb">{grading_html()}</section>',
            f"""<section class="pb"><h2 id="setup">Setup and tools</h2>
<ul><li><strong>Engine:</strong> Godot 4.7.2 (Standard), installed portable in <code>Engine/</code>. The course moves to 4.8 when it's stable.</li>
<li><strong>Projects:</strong> <code>Projects/</code> holds <code>00_Sandbox</code> (ungraded playground) and one folder per module. Open them via Project Manager → Scan.</li>
<li><strong>Testing:</strong> GUT 9.7.1 inside each project; run <code>check.bat</code>. GitHub Actions re-runs passed stages on every push.</li>
<li><strong>Pixel art:</strong> Pixelorama (free, primary) or Aseprite (~$20, paid, optional). Palettes from Lospec.</li>
<li><strong>Audio:</strong> jsfxr / ChipTone for SFX, BeepBox / LMMS for music, Audacity for editing.</li>
<li><strong>Logs and tracking:</strong> <code>Sessions/</code> (daily logs), <code>Attendance/</code>, <code>EvaluationsandCertificates/</code>, <code>Emergencies/ACTION_ITEMS.md</code>.</li>
<li><strong>Costs:</strong> all software except Aseprite (~$20; Pixelorama is free) and most resources are free. <strong>Recommended paid books</strong> are Pixel Logic, A Theory of Fun and The Art of Game Design. Free substitutes: saint11's pixel-art tutorials, and Game Maker's Toolkit and Design Doc videos. Other paid books are optional extra depth.</li></ul></section>"""]

    for mod in MODULES:
        color = MOD_COLORS[mod["n"] - 1]
        ws = [w for w in seq if w["module"] == mod["n"]]
        p = mod["project"]
        stages = "".join(f"<li>{esc(s)}</li>" for s in p["stages"])
        out = "".join(f"<li>{esc(o)}</li>" for o in mod["outcomes"])
        body.append(f"""<section class="pb"><h2 id="m{mod['n']}"><span class="pill mod" style="background:{color}">Module {mod['n']}</span> {esc(mod['title'])}</h2>
<p><em>{esc(mod['tagline'])}</em> · Weeks {ws[0]['n']}–{ws[-1]['n']} · {fmt_date(ws[0]['start'], False)} – {fmt_date(ws[-1]['end'])}</p>
<div class="grid cols-2"><div class="card"><h3>Learning outcomes</h3><ul>{out}</ul></div>
<div class="card"><h3>Project: {esc(p['name'])}</h3><p>{esc(p['summary'])}</p><p class="small muted">Folder: <code>{esc(p['folder'])}</code></p><ol class="small">{stages}</ol></div></div></section>""")
        for w in ws:
            con = "".join(f"<li>{md_inline(c)}</li>" for c in w["concepts"])
            extra = f'<div class="card avoid"><strong>Concepts and sub-concepts</strong><ul>{con}</ul></div>' if con else ""
            body.append(f"""<section class="avoid"><h3>{week_label(w)} · {esc(w['title'])}</h3>
<p class="small muted">{fmt_date(w['start'])} → {fmt_date(w['end'])} · Project: {esc(w['stages'])} · Evaluation: {esc(w['eval_focus'])}</p>
<p><strong>The big idea:</strong> {md_inline(w['big'])}</p>{extra}{plan_table(w)}{groups_html(w)}</section>""")

    body.append('<section class="pb"><h2 id="final">Buffer weeks, the gap and the Final Total Evaluation</h2>')
    for w in seq:
        if w["kind"] in ("buffer", "gap", "final"):
            body.append(f"<section class='avoid'><h3>Week {w['n']} · {esc(w['title'])}</h3><p class='small muted'>{fmt_date(w['start'])} → {fmt_date(w['end'])}</p>"
                        f"<p>{md_inline(w['big'])}</p>{plan_table(w)}{groups_html(w)}</section>")
    body.append("</section>")

    kinds = {}
    for rid in usage:
        kinds[RES[rid]["kind"]] = kinds.get(RES[rid]["kind"], 0) + 1
    krow = " · ".join(f"{k}: {v}" for k, v in sorted(kinds.items(), key=lambda x: -x[1]))
    body.append(f"""<section class="pb"><h2 id="resources">Resources</h2>
<p><strong>{len(usage)}</strong> resources are scheduled by day, minutes and strategy in the week plans above ({krow}). Plus a reference shelf, tools, asset sources and communities. The <a href="{PAGES}Other_Materials/resources.html">resources webpage</a> lists all {len(RES)} of them by module (in order of first use, with when, how long and how) and as one combined list. It also explains which links from your notes were <em>not</em> used, and why.</p>
<p>Every link was checked live on 2026-11-28. YouTube lengths, titles and dates come from the videos themselves. Videos made for Godot 3 are labelled "concept only".</p>
<h3>Primary, Supplement and Reference</h3>
<p>Each week's resources are grouped <strong>by topic</strong> (a stage block, a mini-course or the pixel-art track) in the <em>Resources by topic</em> box under that week's plan, and every resource line in the plans carries its label. The resources webpage shows the same groups under <em>By topic</em>.</p>
{roles_legend_html()}</section>""")

    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Godot Course Syllabus</title><style>{CSS}{PRINT_CSS}</style></head><body><main class="wrap">{''.join(body)}</main></body></html>"""
    out = ROOT / "SyllabusandOutline" / "Syllabus.html"
    out.write_text(page, encoding="utf-8")
    return out

# --------------------------------------------------------------------------- schedule (print)
def build_schedule_print(seq):
    rows = ""
    for w in seq:
        mod = f'<span class="pill mod" style="background:{MOD_COLORS[w["module"]-1]}">M{w["module"]}</span>' if w["module"] else f'<span class="pill">{w["kind"].upper()}</span>'
        rows += (f"<tr><td><strong>W{w['n']}</strong></td><td>{fmt_date(w['start'], False)} – {fmt_date(w['end'], False)} {w['end'].year}</td>"
                 f"<td>{mod}</td><td>{esc(w['title'])}</td><td class='small'>{esc(w['stages'])}</td><td class='small'>{esc(w['eval_focus'])}</td></tr>")
    detail = []
    for w in seq:
        cells = ""
        for d in DAYS:
            items = [(i, e) for i, e in enumerate(w["plan"]) if e[0] == d]
            date = w["start"] + timedelta(days=DAYS.index(d))
            lines = "".join(f"<div class='it'><b>{hm(m)}</b> {STRATEGIES[s][0]}: "
                            f"{(rl_tag(w['roles'][i][0], r) + md_inline(RES[r]['title']) + ' · ') if r else ''}{md_inline(t)}</div>"
                            for i, (_, m, s, r, t) in items)
            cells += f"<td><div class='dh'>{d} {date.strftime('%d %b')}</div>{lines}</td>"
        color = MOD_COLORS[w["module"] - 1] if w["module"] else "#777"
        detail.append(f"<section class='avoid wk' style='border-left:5px solid {color}'><h3>{week_label(w)} · {esc(w['title'])} "
                      f"<span class='muted small'>({fmt_date(w['start'])} → {fmt_date(w['end'])})</span></h3>"
                      f"<table class='days'><tr>{cells}</tr></table></section>")
    extra_css = """@page{size:A4 landscape;margin:10mm}
.days td{width:14.28%;font-size:8pt;line-height:1.3;border:1px solid var(--border);padding:4px}.dh{font-weight:700;margin-bottom:3px}.it{margin-bottom:4px}
.wk{padding-left:8px;margin:10px 0}.wk h3{margin:.2em 0 .4em;font-size:11.5pt}@media print{body{font-size:9.5pt}}
.days .role{font-size:6.5pt;padding:0 .35em;margin-right:2px}"""
    legend = " · ".join(f"{rl_tag(c)} <strong>{role_name(c)}</strong>: {esc(d)}" for c, (n, d) in ROLE_INFO.items())
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Godot Course Schedule</title><style>{CSS}{PRINT_CSS}{extra_css}</style></head><body><main class="wrap">
<h1>Course Schedule · 59 weeks</h1><p class="muted">{esc(VERSION)} · Learner: {LEARNER} · Weeks run <strong>Saturday → Friday</strong> · Weekly evaluation every <strong>Friday</strong> · Budget 12 h/week (Sat 3.5 h, Sun 3.5 h, Mon–Fri 1 h)</p>
<p class="small">Interactive version: <a href="{PAGES}ScheduleandStrategies/schedule.html">{PAGES}ScheduleandStrategies/schedule.html</a></p>
<p class="small days">Resource labels in the day cells, given per topic: {legend} Paid courses and tools are only ever Supplements, shown as <span class="pill role role-s">S$</span> (paid, optional).</p>
<h2>Overview</h2><div class="tablewrap"><table><thead><tr><th>Week</th><th>Dates</th><th></th><th>Topic</th><th>Project</th><th>Evaluation</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2 class="pb">Week by week</h2>{''.join(detail)}</main></body></html>"""
    out = ROOT / "ScheduleandStrategies" / "Schedule_print.html"
    out.write_text(page, encoding="utf-8")
    return out

# --------------------------------------------------------------------------- data for web pages
def web_data(seq, usage):
    weeks = []
    for w in seq:
        weeks.append(dict(n=w["n"], kind=w["kind"], module=w["module"], mweek=w["mweek"], title=w["title"], big=md_inline(w["big"]),
                          start=w["start"].isoformat(), end=w["end"].isoformat(), stages=w["stages"], eval=w["eval_focus"],
                          concepts=[md_inline(c) for c in w["concepts"]],
                          plan=[dict(day=d, date=(w["start"] + timedelta(days=DAYS.index(d))).isoformat(), min=m, how=STRATEGIES[s][0],
                                     res=r, text=md_inline(t), role=w["roles"][i][0] if r else None, topic=w["roles"][i][1] if r else None)
                                for i, (d, m, s, r, t) in enumerate(w["plan"])]))
    groups, listed = [], {}
    for w in seq:
        for g in w["groups"]:
            groups.append(dict(week=w["n"], module=w["module"], topic=g["topic"],
                               items=[dict(id=it["rid"], role=it["role"], idx=it["idx"], when=item_when(w, it)) for it in g["items"]]))
            for it in g["items"]:
                if not it["idx"]:
                    listed.setdefault(it["rid"], []).append(dict(week=w["n"], module=w["module"], topic=g["topic"], role=it["role"]))
    mods = [dict(n=m["n"], title=m["title"], tagline=m["tagline"], color=MOD_COLORS[m["n"] - 1], project=m["project"]["name"],
                 summary=m["project"]["summary"], folder=m["project"]["folder"], stages=m["project"]["stages"], outcomes=m["outcomes"]) for m in MODULES]
    res = {k: dict(v, total=sum(u["minutes"] for u in usage.get(k, [])), uses=usage.get(k, []), listed=listed.get(k, []),
                   paid=is_paid(k)) for k, v in RES.items()}
    return dict(weeks=weeks, modules=mods, resources=res, strategies={v[0]: v[1] for v in STRATEGIES.values()},
                groups=groups, roles={c: dict(name=n, desc=d) for c, (n, d) in ROLE_INFO.items()}, roles_note=ROLES_NOTE,
                reviewed=[dict(title=a, url=b, why=c) for a, b, c in REVIEWED_NOT_USED], version=VERSION, repo=REPO)


def page_shell(title, desc, body, script, data):
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{esc(desc)}"><title>{esc(title)}</title><style>{CSS}{EXTRA_WEB_CSS}</style></head><body>
<main class="wrap"><nav class="topnav noprint"><a href="../index.html">🏠 Course hub</a><a href="../ScheduleandStrategies/schedule.html">📅 Schedule</a>
<a href="../Other_Materials/resources.html">📚 Resources</a><a href="../SyllabusandOutline/Syllabus.pdf">📄 Syllabus PDF</a>
<span style="flex:1"></span><button id="themeBtn" title="Toggle light/dark">◐ Theme</button></nav>{body}</main>
<script id="data" type="application/json">{payload}</script>
<script>{THEME_JS}{script}</script></body></html>"""


EXTRA_WEB_CSS = r"""
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.week{border-left:6px solid var(--border)}
.week summary{cursor:pointer;list-style:none;display:flex;flex-wrap:wrap;gap:6px 12px;align-items:baseline}
.week summary::-webkit-details-marker{display:none}
.week .wt{font-weight:700;font-size:1.05rem}
.week.current{outline:3px solid var(--accent);outline-offset:2px}
.day{border-top:1px solid var(--border);padding:8px 0;display:grid;grid-template-columns:92px 1fr;gap:8px}
.day .dl{font-weight:700} .day .dl small{display:block;font-weight:400;color:var(--muted)}
.item{display:flex;gap:8px;align-items:flex-start;margin:3px 0}
.item input{margin-top:4px;flex:none}
.item .mins{flex:none;min-width:56px;color:var(--muted);font-size:.88rem;margin-top:1px}
.done .txt{opacity:.55;text-decoration:line-through}
.progress{height:8px;background:var(--surface-2);border-radius:99px;overflow:hidden}.progress>div{height:100%;background:var(--accent)}
.res-row{border-top:1px solid var(--border);padding:10px 0}
.uses{margin:.3em 0 0 0;padding-left:1.1em;font-size:.9rem}
.kv{display:flex;flex-wrap:wrap;gap:6px;margin:.25em 0}
.wkgrp{border-top:1px solid var(--border);margin-top:10px}.wkgrp h3{margin:.7em 0 .2em}.wkgrp .grp{margin:.5em 0 0 .2em;padding-left:10px;border-left:3px solid var(--border)}
@media(max-width:560px){.day{grid-template-columns:1fr}.wrap{padding:16px 16px 48px}h1{font-size:1.6rem}}
"""

THEME_JS = r"""
(function(){var b=document.getElementById('themeBtn');if(!b)return;var k='godot-course-theme';
function get(){try{return localStorage.getItem(k)}catch(e){return null}}function set(v){try{localStorage.setItem(k,v)}catch(e){}}
var t=get();if(t)document.documentElement.setAttribute('data-theme',t);
b.onclick=function(){var cur=document.documentElement.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
var nx=cur==='dark'?'light':'dark';document.documentElement.setAttribute('data-theme',nx);set(nx);};})();
var DATA=JSON.parse(document.getElementById('data').textContent);
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function hm(m){var h=Math.floor(m/60),r=m%60;return h?(r?h+' h '+String(r).padStart(2,'0'):h+' h'):r+' min'}
function fmt(d){return new Date(d+'T12:00:00').toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'})}
function rolePill(c,r){if(!c)return '';var x=DATA.roles[c];return '<span class="pill role role-'+c.toLowerCase()+'" title="'+esc(x.desc)+'">'+esc(x.name)+(c==='S'&&r&&r.paid?' · paid, optional':'')+'</span>'}
function store(){try{return JSON.parse(localStorage.getItem('godot-course-done')||'{}')}catch(e){return {}}}
function save(o){try{localStorage.setItem('godot-course-done',JSON.stringify(o))}catch(e){}}
"""

SCHEDULE_JS = r"""
var W=DATA.weeks,M=DATA.modules,R=DATA.resources,done=store();
var today=new Date();today.setHours(12,0,0,0);
function curWeek(){for(var i=0;i<W.length;i++){var s=new Date(W[i].start+'T00:00:00'),e=new Date(W[i].end+'T23:59:59');if(today>=s&&today<=e)return W[i].n}return null}
var CW=curWeek(),OPEN=CW||(today<new Date(W[0].start+'T00:00:00')?1:null),filter='all',q='';
function color(w){return w.module?M[w.module-1].color:'#8a8f98'}
function tag(w){return w.module?'<span class="pill mod" style="background:'+color(w)+'">M'+w.module+'.'+w.mweek+'</span>':'<span class="pill">'+w.kind.toUpperCase()+'</span>'}
function render(){
 var out='';var total=0,dn=0;
 W.forEach(function(w){w.plan.forEach(function(p,i){total++;if(done[w.n+'-'+i])dn++})});
 document.getElementById('prog').innerHTML='<div style="width:'+(100*dn/total).toFixed(1)+'%"></div>';
 document.getElementById('progtxt').textContent=dn+' / '+total+' activities ticked ('+(100*dn/total).toFixed(1)+'%) · saved in this browser only';
 W.forEach(function(w){
  if(filter!=='all'&&String(w.module)!==filter&&!(filter==='other'&&!w.module))return;
  var hay=(w.title+' '+w.stages+' '+w.plan.map(function(p){return p.text+' '+(p.res?R[p.res].title:'')}).join(' ')).toLowerCase();
  if(q&&hay.indexOf(q)<0)return;
  var days='';['Sat','Sun','Mon','Tue','Wed','Thu','Fri'].forEach(function(d){
   var items=w.plan.map(function(p,i){return [p,i]}).filter(function(x){return x[0].day===d});if(!items.length)return;
   var date=items[0][0].date;
   days+='<div class="day"><div class="dl">'+d+'<small>'+fmt(date)+'</small></div><div>'+items.map(function(x){var p=x[0],id=w.n+'-'+x[1],res=p.res?R[p.res]:null;
     return '<label class="item'+(done[id]?' done':'')+'"><input type="checkbox" data-id="'+id+'"'+(done[id]?' checked':'')+'><span class="mins">'+hm(p.min)+'</span><span class="txt"><span class="pill">'+esc(p.how)+'</span> '+
      (res?rolePill(p.role,res)+' <a href="'+esc(res.url)+'" target="_blank" rel="noopener">'+esc(res.title)+'</a> <span class="muted small">('+esc(res.by)+')</span> · ':'')+p.text+'</span></label>'}).join('')+'</div></div>'});
  var con=w.concepts.length?'<details><summary class="small"><strong>Concepts ('+w.concepts.length+')</strong></summary><ul>'+w.concepts.map(function(c){return '<li>'+c+'</li>'}).join('')+'</ul></details>':'';
  out+='<details class="card week'+(w.n===CW?' current':'')+'" id="w'+w.n+'" style="border-left-color:'+color(w)+'"'+(w.n===OPEN?' open':'')+'><summary>'+tag(w)+
   '<span class="wt">Week '+w.n+' · '+esc(w.title)+'</span><span class="muted small">'+fmt(w.start)+' → '+fmt(w.end)+(w.n===CW?' · <strong>THIS WEEK</strong>':'')+'</span></summary>'+
   '<p>'+w.big+'</p><p class="small"><strong>Project:</strong> '+esc(w.stages)+' · <strong>Evaluation:</strong> '+esc(w.eval)+'</p>'+con+days+'</details>';
 });
 document.getElementById('weeks').innerHTML=out||'<p class="muted">No weeks match.</p>';
 document.querySelectorAll('input[data-id]').forEach(function(cb){cb.onchange=function(){if(cb.checked)done[cb.dataset.id]=1;else delete done[cb.dataset.id];save(done);cb.closest('.item').classList.toggle('done',cb.checked);render()}});
}
var chips='<button data-f="all" class="active">All</button>'+M.map(function(m){return '<button data-f="'+m.n+'" style="border-color:'+m.color+'">M'+m.n+'</button>'}).join('')+'<button data-f="other">Buffers, gap & final</button>';
document.getElementById('chips').innerHTML=chips;
document.querySelectorAll('#chips button').forEach(function(b){b.onclick=function(){filter=b.dataset.f;document.querySelectorAll('#chips button').forEach(function(x){x.classList.toggle('active',x===b)});render()}});
document.getElementById('q').oninput=function(e){q=e.target.value.toLowerCase().trim();render()};
document.getElementById('jump').onclick=function(){var n=OPEN||1;var el=document.getElementById('w'+n);if(el){el.open=true;el.scrollIntoView({behavior:'smooth'})}};
var first=W[0].start,last=W[W.length-1].end;
document.getElementById('status').innerHTML=CW?'You are in <strong>Week '+CW+'</strong>.':(today<new Date(first+'T00:00:00')?'The course starts <strong>'+fmt(first)+'</strong>. Week 1 is ready below.':'Course period ended '+fmt(last)+'.');
document.getElementById('mods').innerHTML=M.map(function(m){var ws=W.filter(function(w){return w.module===m.n});return '<div class="card" style="border-top:5px solid '+m.color+'"><strong>M'+m.n+' · '+esc(m.title)+'</strong><div class="small muted">W'+ws[0].n+'–W'+ws[ws.length-1].n+' · '+fmt(ws[0].start)+' → '+fmt(ws[ws.length-1].end)+'</div><div class="small">Project: '+esc(m.project)+'</div></div>'}).join('');
render();
"""

def build_schedule_web(data):
    body = f"""<h1>Course Schedule</h1>
<p class="muted">59 weeks · Saturday → Friday · 12 h/week · weekly evaluation on Fridays · <a href="Schedule.pdf">PDF version</a></p>
<div class="card"><div id="status"></div><div class="progress" id="prog" style="margin:10px 0 4px"></div><div class="small muted" id="progtxt"></div>
<div style="margin-top:10px"><button id="jump" class="active">Jump to this week</button></div></div>
<details class="card"><summary><strong>Resource labels</strong>: {" ".join(role_pill(c) for c in ROLE_INFO)}</summary>{roles_legend_html()}
<p class="small">Every week's resources grouped by topic: <a href="../Other_Materials/resources.html">resources page → By topic</a>.</p></details>
<h2>Modules</h2><div class="grid cols-4" id="mods"></div>
<h2>Weeks</h2><input type="search" id="q" placeholder="Search topics, resources, stages…" aria-label="Search the schedule"><div class="chips" id="chips"></div>
<div id="weeks"></div>"""
    page = page_shell("Godot Course Schedule", "59-week day-by-day schedule for the Godot beginner-to-pro course.", body, SCHEDULE_JS, data)
    out = ROOT / "ScheduleandStrategies" / "schedule.html"
    out.write_text(page, encoding="utf-8")
    return out


RESOURCES_JS = r"""
var R=DATA.resources,M=DATA.modules,W=DATA.weeks,G=DATA.groups,mode='topic',q='',kind='all';
var VERD={CORE:'Scheduled',OPTIONAL:'Optional',REF:'Reference shelf',TOOL:'Tool',ASSETS:'Assets',COMMUNITY:'Community'};
function wk(n){return W[n-1]}
function inMod(x,inModule){return inModule==null||x.module===inModule||(inModule==='other'&&!x.module)}
function pills(r,tot,noverd){return '<div class="kv"><span class="pill">'+esc(r.kind)+'</span><span class="pill">'+esc(r.length)+'</span><span class="pill">'+esc(r.cost)+'</span>'+(r.year?'<span class="pill">'+esc(r.year)+'</span>':'')+(noverd?'':'<span class="pill">'+(VERD[r.verdict]||r.verdict)+'</span>')+(tot?'<span class="pill">scheduled: '+hm(tot)+'</span>':'')+'</div>'}
function card(id,r,inModule){
  var uses=r.uses.filter(function(u){return inMod(u,inModule)});
  var ls=r.listed.filter(function(l){return inMod(l,inModule)});
  var li=uses.map(function(u){return '<li><strong>Week '+u.week+' '+u.day+'</strong> <span class="muted">'+fmt(u.date)+'</span> · '+rolePill(u.role,r)+' <em class="small">'+esc(u.topic)+'</em> · '+hm(u.minutes)+' · <span class="pill">'+esc(u_how(u))+'</span> '+u.detail+'</li>'}).join('')+
   ls.map(function(l){return '<li><strong>Week '+l.week+'</strong> · '+rolePill(l.role,r)+' <em class="small">'+esc(l.topic)+'</em> · <span class="muted">'+(l.role==='R'?'look things up when needed':(l.role==='P'?'free tool for this topic':'optional extra, not scheduled'))+'</span></li>'}).join('');
  var tot=uses.reduce(function(a,u){return a+u.minutes},0);
  return '<div class="res-row"><div><a href="'+esc(r.url)+'" target="_blank" rel="noopener"><strong>'+esc(r.title)+'</strong></a> <span class="muted">· '+esc(r.by)+'</span></div>'+pills(r,tot)+
   (r.note?'<div class="small">'+esc(r.note)+'</div>':'')+(li?'<ul class="uses">'+li+'</ul>':'')+'</div>'}
function gitem(g,it){var r=R[it.id],w=wk(g.week);
  var lines=it.idx.map(function(i){var p=w.plan[i];return '<li><strong>'+fmt(p.date)+'</strong> · '+hm(p.min)+' · <span class="pill">'+esc(p.how)+'</span> '+p.text+'</li>'}).join('');
  return '<div class="res-row"><div>'+rolePill(it.role,r)+' <a href="'+esc(r.url)+'" target="_blank" rel="noopener"><strong>'+esc(r.title)+'</strong></a> <span class="muted">· '+esc(r.by)+'</span></div>'+pills(r,0,true)+
   (lines?'<ul class="uses">'+lines+'</ul>':'<div class="small muted">'+esc(it.when)+'</div>')+'</div>'}
function topicWeeks(inModule){
  var out='',last=null;
  G.forEach(function(g){if(!inMod(g,inModule))return;
   var its=g.items.filter(function(it){return match(it.id,R[it.id])});if(!its.length)return;
   if(g.week!==last){var w=wk(g.week);out+=(last?'</div>':'')+'<div class="wkgrp"><h3>Week '+w.n+(w.module?' · M'+w.module+'.'+w.mweek:'')+' · '+esc(w.title)+' <span class="muted small">'+fmt(w.start)+' → '+fmt(w.end)+' · Project: '+esc(w.stages)+'</span></h3>';last=g.week}
   out+='<div class="grp"><div class="gt">'+esc(g.topic)+'</div>'+its.map(function(it){return gitem(g,it)}).join('')+'</div>'});
  return out?out+'</div>':''}
var HOW={};Object.keys(DATA.strategies).forEach(function(k){HOW[k]=k});
function u_how(u){var map={READ:'Deep read',SKIM:'Skim',WATCH:'Watch',CODE:'Code-along',REBUILD:'Rebuild from memory',BUILD:'Project stage',DRILL:'Drill',DESIGN:'Design exercise',PLAY:'Playtest / critical play',ART:'Pixel-art practice',WRITE:'Write',EVAL:'Weekly evaluation',EXAM:'Exam'};return map[u.strategy]||u.strategy}
function match(id,r){if(kind!=='all'&&r.kind!==kind)return false;if(!q)return true;return (r.title+' '+r.by+' '+r.note+' '+r.kind).toLowerCase().indexOf(q)>=0}
function render(){
 var out='';
 if(mode==='topic'){
  M.forEach(function(m){var t=topicWeeks(m.n);if(!t)return;
   out+='<section class="card" style="border-top:5px solid '+m.color+'"><h2 style="margin-top:0">M'+m.n+' · '+esc(m.title)+'</h2><p class="small muted">Week by week, topic by topic: <strong>primary first, then supplements, then references</strong>. Each line: when → how long → how (strategy) → exactly what.</p>'+t+'</section>'});
  var ot=topicWeeks('other');if(ot)out+='<section class="card"><h2 style="margin-top:0">Buffer weeks</h2>'+ot+'</section>';
 } else if(mode==='module'){
  M.forEach(function(m){
   var ids=Object.keys(R).filter(function(id){return R[id].uses.some(function(u){return u.module===m.n})&&match(id,R[id])});
   ids.sort(function(a,b){var fa=R[a].uses.filter(function(u){return u.module===m.n})[0],fb=R[b].uses.filter(function(u){return u.module===m.n})[0];return fa.date<fb.date?-1:fa.date>fb.date?1:0});
   if(!ids.length)return;
   var tot=ids.reduce(function(a,id){return a+R[id].uses.filter(function(u){return u.module===m.n}).reduce(function(x,u){return x+u.minutes},0)},0);
   out+='<section class="card" style="border-top:5px solid '+m.color+'"><h2 style="margin-top:0">M'+m.n+' · '+esc(m.title)+'</h2><p class="small muted">'+ids.length+' resources, <strong>in the order you use them</strong> · '+hm(tot)+' of scheduled resource time. Each line: when → how long → how (strategy) → exactly what.</p><ol>'+
     ids.map(function(id){return '<li>'+card(id,R[id],m.n)+'</li>'}).join('')+'</ol></section>';
  });
  var other=Object.keys(R).filter(function(id){return R[id].uses.some(function(u){return !u.module})&&match(id,R[id])});
  if(other.length)out+='<section class="card"><h2 style="margin-top:0">Buffer, gap and final weeks</h2><ol>'+other.map(function(id){return '<li>'+card(id,R[id],'other')+'</li>'}).join('')+'</ol></section>';
 } else if(mode==='all'){
  var ids=Object.keys(R).filter(function(id){return match(id,R[id])}).sort(function(a,b){return R[a].title.localeCompare(R[b].title)});
  out='<section class="card"><p class="small muted">'+ids.length+' resources, A–Z. Scheduled ones show every use.</p>'+ids.map(function(id){return card(id,R[id],null)}).join('')+'</section>';
 } else if(mode==='shelf'){
  ['OPTIONAL','REF','TOOL','ASSETS','COMMUNITY'].forEach(function(v){
   var ids=Object.keys(R).filter(function(id){return R[id].verdict===v&&match(id,R[id])});if(!ids.length)return;
   out+='<section class="card"><h2 style="margin-top:0">'+VERD[v]+'</h2>'+ids.map(function(id){return card(id,R[id],null)}).join('')+'</section>'});
 } else {
  out='<section class="card"><h2 style="margin-top:0">Reviewed from your notes, but not adopted</h2><p class="small muted">Every link in Notes/LinksandStuffs.txt was checked. These were left out on purpose, and here is why.</p><div class="tablewrap"><table><thead><tr><th>Link</th><th>Why not</th></tr></thead><tbody>'+
   DATA.reviewed.map(function(x){return '<tr><td><a href="'+esc(x.url)+'" target="_blank" rel="noopener">'+esc(x.title)+'</a></td><td>'+esc(x.why)+'</td></tr>'}).join('')+'</tbody></table></div></section>';
 }
 document.getElementById('list').innerHTML=out||'<p class="muted">Nothing matches.</p>';
}
var kinds=['all'].concat(Array.from(new Set(Object.keys(R).map(function(k){return R[k].kind}))).sort());
document.getElementById('kinds').innerHTML=kinds.map(function(k){return '<button data-k="'+esc(k)+'"'+(k==='all'?' class="active"':'')+'>'+(k==='all'?'All types':esc(k))+'</button>'}).join('');
document.querySelectorAll('#kinds button').forEach(function(b){b.onclick=function(){kind=b.dataset.k;document.querySelectorAll('#kinds button').forEach(function(x){x.classList.toggle('active',x===b)});render()}});
document.querySelectorAll('#modes button').forEach(function(b){b.onclick=function(){mode=b.dataset.m;document.querySelectorAll('#modes button').forEach(function(x){x.classList.toggle('active',x===b)});render()}});
document.getElementById('q').oninput=function(e){q=e.target.value.toLowerCase().trim();render()};
var sched=Object.keys(R).filter(function(k){return R[k].uses.length}).length;
document.getElementById('stats').innerHTML='<div class="card"><div class="stat">'+Object.keys(R).length+'</div><div class="muted">resources in total</div></div><div class="card"><div class="stat">'+sched+'</div><div class="muted">scheduled day by day</div></div><div class="card"><div class="stat">'+DATA.reviewed.length+'</div><div class="muted">reviewed and rejected (with reasons)</div></div><div class="card"><div class="stat">'+hm(Object.keys(R).reduce(function(a,k){return a+R[k].total},0))+'</div><div class="muted">scheduled resource time</div></div>';
render();
"""

def build_resources_web(data):
    legend = "".join(f"<tr><td><span class='pill'>{esc(k)}</span></td><td>{esc(v)}</td></tr>" for k, v in data["strategies"].items())
    body = f"""<h1>Course Resources</h1>
<p class="muted">Every resource for the 8 modules in one place: <strong>grouped by topic</strong> with a <strong>Primary / Supplement / Reference</strong> label, <strong>by module, in the order you use them</strong>, with <strong>when</strong> (week/day/date), <strong>how long</strong>, and <strong>how</strong> (strategy). Plus one combined list. Links checked 2026-11-28.</p>
<div class="grid cols-4" id="stats"></div>
<details class="card" open><summary><strong>Resource labels</strong>: {" ".join(role_pill(c) for c in ROLE_INFO)}</summary>{roles_legend_html()}</details>
<div class="chips" id="modes"><button data-m="topic" class="active">By topic (primary → supplement → reference)</button><button data-m="module">By module (in order)</button><button data-m="all">Combined list A–Z</button><button data-m="shelf">Optional, reference, tools, assets, community</button><button data-m="rejected">Reviewed, not used</button></div>
<input type="search" id="q" placeholder="Search resources…" aria-label="Search resources"><div class="chips" id="kinds"></div>
<div id="list"></div>
<details class="card"><summary><strong>Strategy legend</strong>: what "Code-along", "Deep read" etc. mean</summary><div class="tablewrap"><table><tbody>{legend}</tbody></table></div></details>"""
    page = page_shell("Godot Course Resources", "Every resource for the Godot course, by module and combined.", body, RESOURCES_JS, data)
    out = ROOT / "Other_Materials" / "resources.html"
    out.write_text(page, encoding="utf-8")
    return out


def build_index(seq):
    mods = "".join(f'<div class="card" style="border-top:5px solid {MOD_COLORS[m["n"]-1]}"><strong>M{m["n"]} · {esc(m["title"])}</strong><div class="small muted">{esc(m["tagline"])}</div></div>' for m in MODULES)
    body = f"""<main class="wrap"><nav class="topnav"><span style="flex:1"></span><button id="themeBtn">◐ Theme</button></nav>
<h1>Godot Game Dev and Design · Beginner → Pro</h1>
<p class="muted">{LEARNER}'s 59-week, 8-module, project-based course · Godot 4.7 · 2D RPGs (cozy + JRPG) · starts {fmt_date(seq[0]['start'])}</p>
<div class="grid cols-3">
<a class="card" href="ScheduleandStrategies/schedule.html" style="text-decoration:none"><div class="stat">📅</div><strong>Schedule</strong><div class="small muted">Day by day, with progress tracking</div></a>
<a class="card" href="Other_Materials/resources.html" style="text-decoration:none"><div class="stat">📚</div><strong>Resources</strong><div class="small muted">By module + combined list</div></a>
<a class="card" href="SyllabusandOutline/Syllabus.pdf" style="text-decoration:none"><div class="stat">📄</div><strong>Syllabus PDF</strong><div class="small muted">The full programme</div></a></div>
<h2>Modules</h2><div class="grid cols-2">{mods}</div>
<p class="small muted">Schedule PDF: <a href="ScheduleandStrategies/Schedule.pdf">Schedule.pdf</a> · Repository: <a href="{REPO}">{REPO}</a></p></main>"""
    theme = THEME_JS.split("var DATA")[0]
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Godot Course Hub</title>
<meta name="description" content="Hub for Rimon's Godot beginner-to-pro course."><style>{CSS}</style></head><body>{body}<script>{theme}</script></body></html>"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")

# --------------------------------------------------------------------------- weekly markdown guides
def build_week_guides(seq):
    d = ROOT / "SyllabusandOutline" / "Weeks"
    d.mkdir(parents=True, exist_ok=True)
    for w in seq:
        lines = [f"# Week {w['n']}: {md_plain(w['title'])}", "",
                 f"**{fmt_date(w['start'])} → {fmt_date(w['end'])}**" + (f" · Module {w['module']}, week {w['mweek']}" if w['module'] else "") +
                 f" · Project: {w['stages']} · Evaluation: {w['eval_focus']}", "", f"> **The big idea:** {md_plain(w['big'])}", ""]
        if w.get("eval_mix"):
            x = EVAL_MIXES[w["eval_mix"]]
            lines += [f"> **Friday evaluation mix: {x['name']}**: quiz {x['quiz']}% (~{x['q_min']} min) · micro-task {x['task']}% (~{x['t_min']} min) · process {x['process']}%. "
                      f"(This week is {round(w['theory_share']*100)}% theory by study time.)", ""]
        if w["concepts"]:
            lines += ["## Concepts and sub-concepts", ""] + [f"- {md_plain(c)}" for c in w["concepts"]] + [""]
        if w["groups"]:
            lines += ["## Resources by topic", "",
                      "> " + " · ".join(f"**{n}**: {d}" for c, (n, d) in ROLE_INFO.items())
                      + " Short of time? Skip supplements first, never a primary. Paid courses and tools are only ever Supplements (*paid, optional*).", ""]
            for g in w["groups"]:
                lines += [f"### {md_plain(g['topic'])}", ""]
                for it in g["items"]:
                    R = RES[it["rid"]]
                    paid = ", paid, optional" if it["role"] == "S" and is_paid(it["rid"]) else ""
                    lines.append(f"- **{role_name(it['role'])}**{paid}: [{R['title']}]({R['url']}) ({R['by']}) · {item_when(w, it)}")
                lines.append("")
        lines += ["## Day-by-day plan", "", "| Day | Time | How | Role | What exactly |", "|---|---|---|---|---|"]
        for i, (day, m, s, r, t) in enumerate(w["plan"]):
            date = w["start"] + timedelta(days=DAYS.index(day))
            res = f"[{RES[r]['title']}]({RES[r]['url']}) ({RES[r]['by']}): " if r else ""
            role = role_name(w["roles"][i][0]) if r else ""
            lines.append(f"| {day} {date.strftime('%d %b')} | {hm(m)} | {STRATEGIES[s][0]} | {role} | {res}{md_plain(t).replace('|', '/')} |")
        lines += ["", "## How to approach this week",
                  "1. **Saturday starts with theory**: read and watch the fundamentals *before* building.",
                  "2. **Code-alongs happen in `00_Sandbox`**; graded work happens in the module project.",
                  "3. **20-minute rule** when stuck: hint 1 → hint 2 → ask Claude.",
                  "4. Log each session in `Sessions/` and say **\"session done\"**.",
                  "5. **Friday**: say **\"start weekly evaluation\"**." if w["kind"] == "teach" else "5. See the plan above for this special week.",
                  "", f"_Generated from `tools/course_builder` · {VERSION}_", ""]
        (d / f"W{w['n']:02d}.md").write_text("\n".join(lines), encoding="utf-8")

# --------------------------------------------------------------------------- book list
def build_books(usage, groups):
    """groups: the web-data topic groups (week, topic, items with role and idx)."""
    books = [(k, v) for k, v in RES.items() if v["kind"] == "Book"]
    books.sort(key=lambda kv: (kv[1]["cost"] != "Free", kv[1]["verdict"] != "CORE", kv[1]["title"]))
    L = ["# Book list", "", "Every book in the course: free ones first, then paid, with **when** each is used, **how long**, and **how**.",
         "**Paid books marked Core** (Pixel Logic, A Theory of Fun, The Art of Game Design) are strongly recommended. If you'd rather not buy them, use these free substitutes on the same days: Pixel Logic → [saint11's pixel-art tutorials](https://saint11.art/blog/pixel-art-tutorials/); Koster and Schell → Game Maker's Toolkit and Design Doc videos on the topic. Books marked *Optional* are extra depth.", "",
         "**Status** is the book's place in the course overall. Each use below also shows its **role for that topic**: "
         + " · ".join(f"**{n}**: {d}" for c, (n, d) in ROLE_INFO.items()) + " Books can be Primary even when paid.", "",
         "| Book | Author | Cost | Status | Scheduled time | Link |", "|---|---|---|---|---|---|"]
    for k, v in books:
        tot = sum(u["minutes"] for u in usage.get(k, []))
        role = {"CORE": "Core", "OPTIONAL": "Optional", "REF": "Reference"}.get(v["verdict"], v["verdict"])
        L.append(f"| **{v['title']}**{' (' + v['year'] + ')' if v['year'] else ''} | {v['by']} | {v['cost']} | {role} | {hm(tot) if tot else '-'} | [link]({v['url']}) |")
    L += ["", "## When each book is used", ""]
    for k, v in books:
        L += [f"### {v['title']}", "", f"_{v['note']}_" if v["note"] else "", ""]
        uses = usage.get(k, [])
        extra = [f"- Week {g['week']}: **{ROLE_INFO[it['role']][0]}** for *{g['topic']}*. Not scheduled: "
                 + ("an optional extra after the primary." if it["role"] == "S" else "look things up when needed.")
                 for g in groups for it in g["items"] if it["id"] == k and not it["idx"]]
        L += [f"- Week {u['week']} {u['day']} ({u['date']}): **{ROLE_INFO[u['role']][0]}** for *{u['topic']}* · {hm(u['minutes'])}, "
              f"{STRATEGIES[u['strategy']][0]}. {re.sub('<[^>]+>', '', u['detail'])}" for u in uses] + extra \
            or ["- Not scheduled. Optional or extra practice; use it whenever you want more depth."]
        L.append("")
    L += [f"_Generated from `tools/course_builder` · {VERSION}_", ""]
    (ROOT / "Book_listings" / "Books.md").write_text("\n".join(L), encoding="utf-8")

# --------------------------------------------------------------------------- attendance register
def build_attendance(seq):
    p = ROOT / "Attendance" / "Attendance_Register.md"
    if p.exists():
        txt = p.read_text(encoding="utf-8")
        if re.search(r"\|\s*(P|L|A|E|H)\s*\|\s*\[", txt) or re.search(r"\| [\d.]+ \| [PLAEH] \|", txt):
            print("  attendance: register already has marks, not overwriting")
            return
    plan_type = {"Sat": "🔨 Build", "Sun": "🔨 Build", "Mon": "📖 Theory", "Tue": "📖 Theory", "Wed": "📖 Theory", "Thu": "🎨 Art", "Fri": "📝 Weekly eval"}
    L = ["# Attendance Register", "",
         "> Marked by Claude after each session. Policy: `Attendance/README.md`. **P** present · **L** partial · **A** absent · **E** excused · **H** holiday (buffer and gap weeks are pre-marked H, but log any work you do!)",
         "", "## Summary", "", "| Scope | Days counted | P | L | A | E | H | Attendance % |", "|---|---|---|---|---|---|---|---|",
         "| **Overall** | 0 | 0 | 0 | 0 | 0 | 0 | n/a |"] + [f"| Module {m['n']} | 0 | 0 | 0 | 0 | 0 | 0 | n/a |" for m in MODULES] + [
         "", "**Current streak:** 0 days · **Longest streak:** 0 days", ""]
    cur = None
    for w in seq:
        head = f"Module {w['module']}: {module_of(w['module'])['title']}" if w["module"] else w["title"]
        if head != cur:
            L += ["---", "", f"## {head}", ""]
            cur = head
        L += [f"### Week {w['n']}: {fmt_date(w['start'])} → {fmt_date(w['end'])} · {md_plain(w['title'])}", "",
              "| Date | Day | Type | Planned h | Actual h | Mark | Log | Notes |", "|---|---|---|---|---|---|---|---|"]
        for i, d in enumerate(DAYS):
            date = w["start"] + timedelta(days=i)
            t = plan_type[d]
            if w["kind"] == "exam":
                t = {"Sun": "🎓 Practical exam", "Mon": "🎓 Written exam", "Tue": "🎓 Exam part 2", "Fri": "🎓 Project defense"}.get(d, t)
            if w["kind"] == "final":
                t = "🏁 Final evaluation"
            mark = "H" if w["kind"] in ("buffer", "gap") else ""
            L.append(f"| {date.isoformat()} | {d} | {t} | {DAY_BUDGET[d]/60:g} | | {mark} | | |")
        L += ["", f"**Week {w['n']}:** _not started_", ""]
    p.write_text("\n".join(L), encoding="utf-8")
    print("  attendance: full 59-week register written")

# --------------------------------------------------------------------------- PDFs
def find_edge():
    for c in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]:
        if Path(c).exists():
            return c
    return None


def to_pdf(html_path, pdf_path):
    edge = find_edge()
    if not edge:
        print("  !! Microsoft Edge not found, skipping PDF", pdf_path.name)
        return
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        cmd = [edge, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={prof}", "--no-pdf-header-footer",
               "--print-to-pdf-no-header", f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()]
        if pdf_path.exists():
            pdf_path.unlink()
        subprocess.run(cmd, check=False, timeout=300, capture_output=True)
        # Edge can return before the file is fully written: wait until it exists and its size is stable.
        import time
        last = -1
        for _ in range(120):
            size = pdf_path.stat().st_size if pdf_path.exists() else -1
            if size > 0 and size == last:
                break
            last = size
            time.sleep(1)
    print(f"  pdf: {pdf_path.relative_to(ROOT)} ({pdf_path.stat().st_size // 1024} KB)" if pdf_path.exists() else f"  !! PDF failed: {pdf_path}")

# --------------------------------------------------------------------------- main
def main():
    seq = build_sequence()
    problems = validate(seq)
    role_notes = []
    if not problems:
        problems, role_notes = assign_roles(seq)
    if problems:
        print("VALIDATION PROBLEMS:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    usage = resource_usage(seq)
    groups = [g for w in seq for g in w["groups"]]
    counts = {c: sum(1 for g in groups for it in g["items"] if it["role"] == c) for c in ROLE_INFO}
    print(f"OK: {len(seq)} weeks, {sum(len(w['plan']) for w in seq)} activities, {len(usage)}/{len(RES)} resources scheduled, "
          f"{len(groups)} topic groups ({counts['P']} primary, {counts['S']} supplement, {counts['R']} reference labels)")
    for n in role_notes:
        print("  note:", n)
    placed = {it["rid"] for g in groups for it in g["items"]}
    unplaced = [k for k in RES if k not in placed]
    if unplaced:
        print("  note: resources in no topic group (shelf only):", ", ".join(unplaced))
    unused = [k for k, v in RES.items() if v["verdict"] == "CORE" and k not in usage]
    if unused:
        print("  note: CORE resources not scheduled:", ", ".join(unused))
    syl = build_syllabus(seq, usage)
    sp = build_schedule_print(seq)
    data = web_data(seq, usage)
    build_schedule_web(data)
    build_resources_web(data)
    build_index(seq)
    build_week_guides(seq)
    build_books(usage, data["groups"])
    if "--attendance" in sys.argv:
        build_attendance(seq)
    if "--pdf" in sys.argv:
        to_pdf(syl, ROOT / "SyllabusandOutline" / "Syllabus.pdf")
        to_pdf(sp, ROOT / "ScheduleandStrategies" / "Schedule.pdf")
    print("done.")


if __name__ == "__main__":
    main()
