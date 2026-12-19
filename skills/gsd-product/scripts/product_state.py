#!/usr/bin/env python3
"""gsdProduct state, routing, and gate helper. Stdlib only; no git required.

Commands (all take --repo DIR, the folder that holds .product/):
  init        create .product/ and STATE.md at frame/active
  status      JSON: state, artifacts present, route, next action
  route       JSON: the one action the router should take
  transition  guarded state change; `done` runs that phase's gate first
  check GATE  run a gate: intent | research | decide | spec | roadmap
  archive     move a finished initiative into .product/archive/

Exit 0 on success, 1 on a failed gate or guard, 2 on a usage error.
"""
import argparse
import datetime
import json
import re
import shutil
import sys
from pathlib import Path

PIPE = "gsd-product/v1"
PHASES = ["frame", "research", "decide", "spec", "roadmap"]
LANES = {
    "standard": ["frame", "research", "decide", "spec", "roadmap"],
    "quick": ["frame", "spec", "roadmap"],
}
STATUSES = ("active", "blocked", "done")
GATE_OF = {"frame": "intent", "research": "research", "decide": "decide",
           "spec": "spec", "roadmap": "roadmap"}
CONF = ("high", "medium", "low")


def die(msg, code=1):
    print(json.dumps({"ok": False, "error": msg}, indent=2))
    sys.exit(code)


def root(repo):
    return Path(repo).resolve() / ".product"


# ----------------------------------------------------------------- state io
def read_state(repo):
    f = root(repo) / "STATE.md"
    if not f.is_file():
        return None
    text = f.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m:
        die("STATE.md has no frontmatter; repair by hand or archive")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    if fm.get("pipeline") != PIPE:
        die("STATE.md pipeline marker is %r, expected %s" % (fm.get("pipeline"), PIPE))
    if fm.get("phase") not in PHASES or fm.get("status") not in STATUSES:
        die("STATE.md has an invalid phase/status")
    fm.setdefault("lane", "standard")
    fm.setdefault("initiative", "null")
    return {"fm": fm, "body": m.group(2)}


def write_state(repo, fm, body, event):
    fm["updated"] = datetime.date.today().isoformat()
    head = "\n".join("%s: %s" % (k, fm[k]) for k in
                     ("pipeline", "initiative", "lane", "phase", "status", "updated"))
    body = body.rstrip("\n") + "\n- %s %s\n" % (fm["updated"], event)
    f = root(repo) / "STATE.md"
    tmp = f.with_suffix(".tmp")
    tmp.write_text("---\n%s\n---\n%s" % (head, body), encoding="utf-8")
    tmp.replace(f)


def seq(lane):
    return LANES.get(lane, LANES["standard"])


# --------------------------------------------------------------- md parsing
def read(p):
    p = Path(p)
    return p.read_text(encoding="utf-8") if p.is_file() else None


def section(text, heading):
    """Body of `## heading` up to the next `## `, or None."""
    m = re.search(r"^## %s[ \t]*\n(.*?)(?=^## |\Z)" % re.escape(heading), text, re.S | re.M)
    return m.group(1) if m else None


def rows(text, prefix):
    out = []
    for line in text.splitlines():
        if re.match(r"^\|\s*%s\d+\s*\|" % prefix, line):
            out.append([c.strip() for c in line.strip().strip("|").split("|")])
    return out


PLACEHOLDER = re.compile(r"^\s*(?:\d+\.|-|\*)?\s*<[^<>]{2,}>\s*$|^\s*\|\s*<")


def placeholders(text, name):
    errs = []
    body = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for i, line in enumerate(body.splitlines(), 1):
        if PLACEHOLDER.match(line):
            errs.append("%s: unfilled template placeholder: %s" % (name, line.strip()[:70]))
    return errs[:5]


def sc_ids(intent):
    s = section(intent, "Success criteria") or ""
    return ["SC%s" % m.group(1) for m in re.finditer(r"^\s*(\d+)\.\s+\S", s, re.M)]


def open_questions(intent):
    s = section(intent, "Open questions") or ""
    res = re.findall(r"\[RESEARCH\]\s*(.+)", s)
    nu = re.findall(r"\[NEEDS-USER\]\s*(.+)", s)
    return [q.strip() for q in res], [q.strip() for q in nu]


# -------------------------------------------------------------------- gates
def gate_intent(repo, lane=None):
    t = read(root(repo) / "frame" / "INTENT.md")
    if t is None:
        return ["missing .product/frame/INTENT.md"]
    errs = placeholders(t, "INTENT.md")
    for h in ("Summary", "Problem", "Users", "Success criteria", "Edge coverage",
              "Guardrails", "Scope: in", "Scope: out", "Constraints", "Risks",
              "Open questions", "Corrections"):
        s = section(t, h)
        if s is None:
            errs.append("INTENT.md missing section '## %s'" % h)
        elif h not in ("Corrections", "Open questions") and not re.sub(r"<!--.*?-->", "", s, flags=re.S).strip():
            errs.append("INTENT.md section '## %s' is empty" % h)
    scs = sc_ids(t)
    if not scs:
        errs.append("INTENT.md has no numbered success criteria")
    # edge table
    edges = rows(section(t, "Edge coverage") or "", "E")
    ids = [r[0] for r in edges]
    if ids != ["E%d" % (i + 1) for i in range(len(ids))]:
        errs.append("Edge ids must be contiguous from E1")
    covered = set()
    for r in edges:
        if len(r) < 5:
            errs.append("Edge row %s needs 5 cells" % r[0]); continue
        if not re.match(r"^(SC\d+)$", r[1]) or r[1] not in scs:
            errs.append("%s: criterion %r is not a defined SC" % (r[0], r[1]))
        else:
            covered.add(r[1])
        if not re.match(r"^(criterion SC\d+|requirement|dismissed)$", r[3]):
            errs.append("%s: disposition must be 'criterion SCn', 'requirement', or 'dismissed'" % r[0])
        elif r[3].startswith("criterion"):
            if r[3].split()[1] not in scs:
                errs.append("%s: disposition names an undefined criterion" % r[0])
        elif not r[4]:
            errs.append("%s: Detail is required unless disposition is 'criterion SCn'" % r[0])
    for sc in scs:
        if sc not in covered:
            errs.append("no Edge row covers %s (use category 'none', dismissed, with a reason)" % sc)
    # guardrail table
    gs = rows(section(t, "Guardrails") or "", "G")
    if not gs:
        errs.append("Guardrails table has no rows (a single 'all' / none / dismissed row is allowed)")
    gids = [r[0] for r in gs]
    if gids != ["G%d" % (i + 1) for i in range(len(gids))]:
        errs.append("Guardrail ids must be contiguous from G1")
    for r in gs:
        if len(r) < 5:
            errs.append("Guardrail row %s needs 5 cells" % r[0]); continue
        if r[1] != "all" and r[1] not in scs:
            errs.append("%s: criterion %r is not a defined SC" % (r[0], r[1]))
        if not re.match(r"^(criterion SC\d+|requirement|judgment|dismissed)$", r[3]):
            errs.append("%s: disposition must be 'criterion SCn', 'requirement', 'judgment', or 'dismissed'" % r[0])
        elif not r[3].startswith("criterion") and not r[4]:
            errs.append("%s: Detail is required unless disposition is 'criterion SCn'" % r[0])
    if lane == "quick":
        rq, nu = open_questions(t)
        if rq or nu:
            errs.append("quick lane requires no [RESEARCH] or [NEEDS-USER] questions; switch lane to standard")
    return errs


def gate_research(repo):
    r = root(repo)
    intent = read(r / "frame" / "INTENT.md")
    man = read(r / "research" / "RESEARCH.md")
    if intent is None:
        return ["missing INTENT.md"]
    if man is None:
        return ["missing .product/research/RESEARCH.md"]
    errs = []
    rq, _ = open_questions(intent)
    dims = section(man, "Dimensions") or ""
    disp = {}
    for m in re.finditer(r"^- `([a-z0-9-]+)`:\s*(dispatched|skipped)\b", dims, re.M):
        disp[m.group(1)] = m.group(2)
    if not disp:
        errs.append("RESEARCH.md ## Dimensions lists no dimension as dispatched or skipped")
    assign = {}
    qa = section(man, "Question assignments") or ""
    for m in re.finditer(r"^- `\[RESEARCH\]\s*(.+?)`\s*→\s*(.+)$", qa, re.M):
        assign[m.group(1).strip()] = re.findall(r"`([a-z0-9-]+)`", m.group(2))
    for q in rq:
        if q not in assign:
            errs.append("RESEARCH question not assigned: %s" % q[:80])
        elif not assign[q]:
            errs.append("RESEARCH question has no dimension: %s" % q[:80])
    owned = {}
    for q, ds in assign.items():
        for d in ds:
            if disp.get(d) != "dispatched":
                errs.append("question assigned to non-dispatched dimension '%s'" % d)
            owned.setdefault(d, []).append(q)
    for d, st in disp.items():
        if st != "dispatched":
            continue
        if d not in owned:
            errs.append("dispatched dimension '%s' owns no question" % d)
        ev = read(r / "research" / ("evidence-%s.md" % d))
        if ev is None:
            errs.append("missing evidence-%s.md" % d); continue
        errs += placeholders(ev, "evidence-%s.md" % d)
        finds = re.split(r"^## Finding", ev, flags=re.M)[1:]
        if not finds:
            errs.append("evidence-%s.md has no '## Finding'" % d)
        for f in finds:
            for fld in ("Claim", "Source", "Confidence", "Why it matters here"):
                if not re.search(r"^- \*\*%s\*\*:\s*\S" % re.escape(fld), f, re.M):
                    errs.append("evidence-%s.md finding lacks '%s'" % (d, fld)); break
            c = re.search(r"\*\*Confidence\*\*:\s*(\w+)", f)
            if c and c.group(1).lower() not in CONF:
                errs.append("evidence-%s.md confidence must be high|medium|low" % d)
        ans = section(ev, "Assigned questions — answers") or ""
        for q in owned.get(d, []):
            if q[:40] not in ans:
                errs.append("evidence-%s.md does not answer: %s" % (d, q[:70]))
    return errs[:25]


def gate_decide(repo):
    t = read(root(repo) / "research" / "SYNTHESIS.md")
    if t is None:
        return ["missing .product/research/SYNTHESIS.md"]
    errs = placeholders(t, "SYNTHESIS.md")
    for h in ("Settled", "Decisions", "For the spec", "User rulings", "Still unknown"):
        if section(t, h) is None:
            errs.append("SYNTHESIS.md missing section '## %s'" % h)
    dec = section(t, "Decisions") or ""
    blocks = re.split(r"^### ", dec, flags=re.M)[1:]
    settled = re.findall(r"^- \S", section(t, "Settled") or "", re.M)
    if not blocks and not settled:
        errs.append("SYNTHESIS.md has no decisions and nothing settled")
    for b in blocks:
        name = b.splitlines()[0].strip()
        for fld in ("Decision", "Runner-up", "Evidence", "Confidence"):
            if not re.search(r"^- \*\*%s\*\*:\s*\S" % fld, b, re.M):
                errs.append("decision '%s' lacks %s" % (name, fld))
        c = re.search(r"\*\*Confidence\*\*:\s*(\w+)", b)
        if c and c.group(1).lower() not in CONF:
            errs.append("decision '%s' confidence must be high|medium|low" % name)
        ev = re.search(r"\*\*Evidence\*\*:\s*(.+)", b)
        if ev and "evidence-" not in ev.group(1) and "INTENT" not in ev.group(1):
            errs.append("decision '%s' must cite an evidence-*.md file" % name)
    fs = section(t, "For the spec") or ""
    for fld in ("Riskiest assumptions", "Thinnest valuable slice", "Pitfalls → requirements"):
        if not re.search(r"^- \*\*%s\*\*:\s*\S" % re.escape(fld), fs, re.M):
            errs.append("'## For the spec' lacks %s" % fld)
    if re.search(r"\[NEEDS-USER\]", t):
        errs.append("SYNTHESIS.md still has [NEEDS-USER] items; get the ruling, record it, drop the tag")
    return errs[:25]


def req_blocks(prd):
    s = section(prd, "Requirements") or ""
    out = []
    for m in re.finditer(r"^### (R\d+) — (.+?)\n(.*?)(?=^### |\Z)", s, re.S | re.M):
        out.append((m.group(1), m.group(2).strip(), m.group(3)))
    return out


def gate_spec(repo):
    r = root(repo)
    intent = read(r / "frame" / "INTENT.md")
    prd = read(r / "spec" / "PRD.md")
    if intent is None:
        return ["missing INTENT.md"]
    if prd is None:
        return ["missing .product/spec/PRD.md"]
    errs = placeholders(prd, "PRD.md")
    for h in ("Overview", "Requirements", "Intent coverage", "Metrics and instrumentation",
              "Dependencies and assumptions", "Out of scope", "Open questions"):
        if section(prd, h) is None:
            errs.append("PRD.md missing section '## %s'" % h)
    scs = sc_ids(intent)
    reqs = req_blocks(prd)
    if not reqs:
        errs.append("PRD.md has no '### Rn — title' requirements")
    rids = [x[0] for x in reqs]
    if rids != ["R%d" % (i + 1) for i in range(len(rids))]:
        errs.append("requirement ids must be contiguous from R1")
    covered, pinned, musts = set(), set(), 0
    for rid, title, b in reqs:
        pr = re.search(r"^Priority:\s*(must|should|could)\b", b, re.M)
        if not pr:
            errs.append("%s: Priority must be must|should|could" % rid)
        elif pr.group(1) == "must":
            musts += 1
        cv = re.search(r"^Covers:\s*(.+)$", b, re.M)
        cids = re.findall(r"SC\d+", cv.group(1)) if cv else []
        if not cids:
            errs.append("%s: Covers must name at least one SC" % rid)
        for c in cids:
            if c not in scs:
                errs.append("%s: covers undefined %s" % (rid, c))
            covered.add(c)
        if not re.search(r"^Statement:\s*\S", b, re.M):
            errs.append("%s: missing Statement" % rid)
        acc = b.split("Acceptance:", 1)
        if len(acc) < 2 or not re.search(r"^\s*- \S", re.split(r"^\w+:", acc[1], flags=re.M)[0], re.M):
            errs.append("%s: needs Acceptance bullets" % rid)
        pn = re.search(r"^Pins:\s*(.+)$", b, re.M)
        if pn:
            pinned |= set(re.findall(r"[EG]\d+", pn.group(1)))
    if reqs and musts == 0:
        errs.append("PRD.md has no 'must' requirement")
    for sc in scs:
        if sc not in covered:
            errs.append("%s is covered by no requirement" % sc)
    cov = section(prd, "Intent coverage") or ""
    for sc in scs:
        if not re.search(r"^\|\s*%s\s*\|.*R\d+" % sc, cov, re.M):
            errs.append("Intent coverage table lacks a row mapping %s to requirements" % sc)
    for kind, prefix in (("Edge coverage", "E"), ("Guardrails", "G")):
        for row in rows(section(intent, kind) or "", prefix):
            if len(row) >= 4 and row[3] == "requirement" and row[0] not in pinned:
                errs.append("%s is ruled 'requirement' but no requirement has 'Pins: %s'" % (row[0], row[0]))
    allowed = set(re.findall(r"^\|\s*([EG]\d+)\s*\|", intent, re.M))
    for p in pinned:
        if p not in allowed:
            errs.append("Pins references unknown %s" % p)
    oq = section(prd, "Open questions") or ""
    if "[NEEDS-USER]" in oq:
        errs.append("PRD.md has [NEEDS-USER] open questions; resolve before approval")
    return errs[:25]


def gate_roadmap(repo):
    r = root(repo)
    prd = read(r / "spec" / "PRD.md")
    rm = read(r / "ROADMAP.md")
    if prd is None:
        return ["missing PRD.md"]
    if rm is None:
        return ["missing .product/ROADMAP.md"]
    errs = placeholders(rm, "ROADMAP.md")
    reqs = {x[0]: x[2] for x in req_blocks(prd)}
    must = {k for k, b in reqs.items() if re.search(r"^Priority:\s*must", b, re.M)}
    ms = re.findall(r"^### (M\d+) — (.+?)\n(.*?)(?=^### |^## |\Z)", section(rm, "Milestones") or "", re.S | re.M)
    if not ms:
        errs.append("ROADMAP.md has no '### Mn — slug' milestones")
    ids = [m[0] for m in ms]
    if ids != ["M%d" % (i + 1) for i in range(len(ids))]:
        errs.append("milestone ids must be contiguous from M1")
    mapped = set()
    for mid, slug, b in ms:
        for fld in ("Goal", "Outcome metric", "Scope out", "Risks", "Open questions"):
            if not re.search(r"^%s:\s*\S" % fld, b, re.M):
                errs.append("%s: missing %s" % (mid, fld))
        h = re.search(r"^Horizon:\s*(now|next|later)\b", b, re.M)
        if not h:
            errs.append("%s: Horizon must be now|next|later" % mid)
        elif mid == "M1" and h.group(1) != "now":
            errs.append("M1 must be Horizon: now (thinnest valuable slice)")
        if not re.search(r"^Status:\s*(planned|active|shipped|dropped)\b", b, re.M):
            errs.append("%s: Status must be planned|active|shipped|dropped" % mid)
        d = re.search(r"^Depends on:\s*\[(.*?)\]", b, re.M)
        if d is None:
            errs.append("%s: missing 'Depends on: [..]'" % mid)
        else:
            for dep in re.findall(r"M\d+", d.group(1)):
                if int(dep[1:]) >= int(mid[1:]):
                    errs.append("%s depends on non-earlier %s" % (mid, dep))
        rq = re.search(r"^Requirements:\s*(.+)$", b, re.M)
        rl = re.findall(r"R\d+", rq.group(1)) if rq else []
        if not rl:
            errs.append("%s: Requirements must list R ids" % mid)
        for x in rl:
            if x not in reqs:
                errs.append("%s: unknown requirement %s" % (mid, x))
            mapped.add(x)
    deferred = {}
    for m in re.finditer(r"^- (R\d+)\s+—\s+(\S.*)$", section(rm, "Deferred") or "", re.M):
        deferred[m.group(1)] = m.group(2)
    for k in reqs:
        if k not in mapped and k not in deferred:
            errs.append("%s is neither in a milestone nor under '## Deferred' with a reason" % k)
    for k in deferred:
        if k in must:
            errs.append("%s is a 'must' requirement and cannot be deferred" % k)
    if re.search(r"\[NEEDS-USER\]", rm):
        errs.append("ROADMAP.md has [NEEDS-USER] items")
    return errs[:25]


def run_gate(name, repo, lane=None):
    return {"intent": lambda: gate_intent(repo, lane), "research": lambda: gate_research(repo),
            "decide": lambda: gate_decide(repo), "spec": lambda: gate_spec(repo),
            "roadmap": lambda: gate_roadmap(repo)}[name]()


# ------------------------------------------------------------------ routing
NEXT = {
    "frame": ("/gsd-product-frame", "frame the opportunity and approve INTENT.md"),
    "research": ("/gsd-product-research", "dispatch cited research on the open questions"),
    "decide": ("/gsd-product-decide", "synthesize evidence into decisions"),
    "spec": ("/gsd-product-spec", "write the PRD from approved intent and decisions"),
    "roadmap": ("/gsd-product-roadmap", "sequence requirements into a roadmap"),
}


def route(repo):
    st = read_state(repo)
    if st is None:
        return {"action": "init", "phase": "frame", "reason": "no .product/STATE.md"}
    fm = st["fm"]
    s = seq(fm["lane"])
    ph, status = fm["phase"], fm["status"]
    if status in ("active", "blocked"):
        return {"action": "run-phase", "phase": ph, "mode": "resume" if status == "blocked" else "continue",
                "command": NEXT[ph][0], "do": NEXT[ph][1]}
    i = s.index(ph) if ph in s else -1
    if i == len(s) - 1:
        return {"action": "complete", "phase": ph,
                "do": "initiative complete; /gsd-product-comms for updates, or `archive` to start another"}
    nxt = s[i + 1]
    return {"action": "run-phase", "phase": nxt, "mode": "enter", "command": NEXT[nxt][0], "do": NEXT[nxt][1]}


# --------------------------------------------------------------------- cli
def cmd_init(a):
    r = root(a.repo)
    if (r / "STATE.md").exists():
        die("already initialized: %s" % (r / "STATE.md"))
    for d in ("frame", "research", "spec", "comms"):
        (r / d).mkdir(parents=True, exist_ok=True)
    fm = {"pipeline": PIPE, "initiative": a.initiative or "null", "lane": a.lane,
          "phase": "frame", "status": "active"}
    write_state(a.repo, fm, "# State\n\n## Log\n", "initialized at frame/active")
    print(json.dumps({"ok": True, "state": fm}, indent=2))


def cmd_status(a):
    st = read_state(a.repo)
    r = root(a.repo)
    arts = {k: (r / v).is_file() for k, v in {
        "intent": "frame/INTENT.md", "research_manifest": "research/RESEARCH.md",
        "synthesis": "research/SYNTHESIS.md", "prd": "spec/PRD.md", "roadmap": "ROADMAP.md"}.items()}
    out = {"ok": True, "initialized": st is not None, "state": st["fm"] if st else None,
           "artifacts": arts, "route": route(a.repo)}
    intent = read(r / "frame" / "INTENT.md")
    if intent:
        rq, nu = open_questions(intent)
        out["open_questions"] = {"research": len(rq), "needs_user": len(nu)}
    print(json.dumps(out, indent=2))


def cmd_route(a):
    print(json.dumps({"ok": True, "route": route(a.repo)}, indent=2))


def cmd_check(a):
    st = read_state(a.repo)
    lane = st["fm"]["lane"] if st else None
    errs = run_gate(a.gate, a.repo, lane)
    print(json.dumps({"ok": not errs, "gate": a.gate, "errors": errs}, indent=2))
    sys.exit(0 if not errs else 1)


def cmd_transition(a):
    st = read_state(a.repo)
    if st is None:
        die("no STATE.md; run init")
    fm, body = st["fm"], st["body"]
    if a.expect_phase != fm["phase"] or a.expect_status != fm["status"]:
        die("expected %s/%s but state is %s/%s" % (a.expect_phase, a.expect_status, fm["phase"], fm["status"]))
    new_lane = a.set_lane or fm["lane"]
    if a.set_lane and fm["phase"] != "frame":
        die("lane can change only during frame (use --reopen frame)")
    if a.set_lane and a.set_lane not in LANES:
        die("lane must be standard or quick")
    if a.set_initiative and fm["phase"] != "frame":
        die("initiative can be set only during frame")
    s = seq(new_lane)
    np = a.set_phase or fm["phase"]
    ns = a.set_status or fm["status"]
    if np not in PHASES or ns not in STATUSES:
        die("invalid phase/status")
    if np not in s:
        die("phase %s is not in the %s lane" % (np, new_lane))
    cur_i = s.index(fm["phase"]) if fm["phase"] in s else 0
    if a.reopen:
        if s.index(np) > cur_i or ns != "active":
            die("--reopen moves back (or stays) and sets status active")
    elif np != fm["phase"]:
        if s.index(np) != cur_i + 1 or fm["status"] != "done" or ns != "active":
            die("illegal move %s/%s -> %s/%s" % (fm["phase"], fm["status"], np, ns))
    else:
        if fm["status"] == "done" and ns != "done":
            die("a done phase reopens only with --reopen and an owner ruling in --event")
    if ns == "done" and not a.reopen:
        errs = run_gate(GATE_OF[np], a.repo, new_lane)
        if errs:
            print(json.dumps({"ok": False, "gate": GATE_OF[np], "errors": errs}, indent=2))
            sys.exit(1)
    fm.update({"phase": np, "status": ns, "lane": new_lane})
    if a.set_initiative:
        fm["initiative"] = a.set_initiative
    write_state(a.repo, fm, body, "%s/%s — %s" % (np, ns, a.event))
    print(json.dumps({"ok": True, "state": fm, "route": route(a.repo)}, indent=2))


def cmd_archive(a):
    st = read_state(a.repo)
    if st is None:
        die("nothing to archive")
    fm = st["fm"]
    if not (fm["phase"] == "roadmap" and fm["status"] == "done") and not a.force:
        die("initiative is not complete (roadmap/done); use --force with an owner ruling to abandon")
    slug = re.sub(r"[^a-z0-9]+", "-", (fm["initiative"] if fm["initiative"] != "null" else "initiative").lower()).strip("-")
    dest = root(a.repo) / "archive" / ("%s-%s" % (datetime.date.today().isoformat(), slug))
    base, n = dest, 2
    while dest.exists():
        dest = base.with_name("%s-%d" % (base.name, n)); n += 1
    dest.mkdir(parents=True)
    moved = []
    for item in sorted(root(a.repo).iterdir()):
        if item.name == "archive":
            continue
        shutil.move(str(item), str(dest / item.name)); moved.append(item.name)
    print(json.dumps({"ok": True, "archived_to": str(dest), "moved": moved}, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, **kw):
        p = sub.add_parser(name, **kw)
        p.add_argument("--repo", required=True)
        p.set_defaults(fn=fn)
        return p
    p = add("init", cmd_init)
    p.add_argument("--initiative"); p.add_argument("--lane", choices=list(LANES), default="standard")
    add("status", cmd_status); add("route", cmd_route)
    p = add("check", cmd_check); p.add_argument("gate", choices=list(GATE_OF.values()))
    p = add("transition", cmd_transition)
    p.add_argument("--expect-phase", required=True); p.add_argument("--expect-status", required=True)
    p.add_argument("--set-phase"); p.add_argument("--set-status")
    p.add_argument("--set-lane"); p.add_argument("--set-initiative")
    p.add_argument("--reopen", action="store_true"); p.add_argument("--event", required=True)
    p = add("archive", cmd_archive); p.add_argument("--force", action="store_true")
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
