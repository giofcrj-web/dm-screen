#!/usr/bin/env python3
"""Check campaign documents before writing them to the screen's database.

Usage:
  python3 tools/check.py session.json [more.json ...] [--art art.json] [--monsters monsters.json] [--party party.json]

Each file holds one document as JSON: a session (has "sections") or a campaign
document (overview, threads, reveals, glossary...). --art, --monsters and --party
are the current campaign/art, campaign/monsters and campaign/party documents, so
art keys, fight monsters and thread players can be checked against them.
Prints problems and exits with 1 if there are any.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = re.compile(r"^[a-z0-9-]{1,40}$")


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def bullets_ok(text):
    """The screen renders a block as a list only if every line is a list item."""
    out = []
    for block in re.split(r"\n\s*\n", text or ""):
        lines = [l for l in block.split("\n") if l.strip()]
        items = [l for l in lines if re.match(r"^\s*(- |\d+\. )", l)]
        if items and len(items) != len(lines):
            out.append(block.strip().split("\n")[0][:60])
    return out


def check_session(doc, name, art, monsters):
    p = []
    if not isinstance(doc.get("sections"), list):
        return [f"{name}: no sections list"]
    if doc.get("status") not in ("ready", "draft", "played"):
        p.append(f"{name}: status should be ready, draft or played")
    ids = set()

    def check_sec(s, where, top=True):
        sid = s.get("id")
        if top:
            if not sid or not KEY.match(str(sid)):
                p.append(f"{name} {where}: id missing or not lowercase-dash")
            elif sid in ids:
                p.append(f"{name} {where}: duplicate id {sid}")
            ids.add(sid)
        body = s.get("body", "")
        blocks = [b for b in re.split(r"\n\s*\n", body) if b.strip()]
        for r in s.get("read", []) or []:
            at = r.get("at")
            if not at:
                p.append(f"{name} {where}: read box '{r.get('label', '')}' has no 'at'")
            else:
                hits = [b for b in blocks if at in b]
                if not hits:
                    p.append(f"{name} {where}: read 'at' not found in body: {at!r}")
        for b in bullets_ok(body) + bullets_ok(s.get("before", "")):
            p.append(f"{name} {where}: block mixes list items and plain lines (won't render as a list): {b!r}")
        for k in s.get("imgs", []) or []:
            if art is not None and k not in art:
                p.append(f"{name} {where}: image key not in campaign/art: {k}")
        for n in s.get("npcs", []) or []:
            if not n.get("looks"):
                p.append(f"{name} {where}: NPC {n.get('name')} has no looks")

    for i, s in enumerate(doc["sections"]):
        check_sec(s, f"section {s.get('id', i)}")
        for j, w in enumerate(s.get("whatif", []) or []):
            if not w.get("label"):
                p.append(f"{name} section {s.get('id')}: whatif {j} has no label")
            check_sec(w, f"section {s.get('id')} whatif {j}", top=False)
    for n in doc.get("npcs", []) or []:
        for f in ("name", "role", "looks", "voice", "wants"):
            if not n.get(f):
                p.append(f"{name}: NPC {n.get('name', '?')} has no {f}")
        if n.get("img") and art is not None and n["img"] not in art:
            p.append(f"{name}: NPC {n.get('name')} img not in campaign/art: {n['img']}")
    for x in doc.get("stats", []) or []:
        if not x.get("looks"):
            p.append(f"{name}: stat block {x.get('name')} has no looks")
    for f in doc.get("fights", []) or []:
        for m in f.get("monsters", []) or []:
            if m.get("m") not in monsters:
                p.append(f"{name}: fight '{f.get('name')}' monster not in the monster list: {m.get('m')!r}")
    b = (doc.get("banner") or {}).get("img")
    if b and art is not None and b not in art:
        p.append(f"{name}: banner img not in campaign/art: {b}")
    return p


def check_campaign(doc, name, art, party):
    p = []
    for th in doc.get("threads", []) or []:
        st = th.get("stages") or []
        if not 1 <= int(th.get("stage", 1) or 1) <= max(1, len(st)):
            p.append(f"{name}: thread {th.get('id')} stage out of range")
        for x in th.get("players", []) or []:
            if party is not None and x.get("pc") not in party:
                p.append(f"{name}: thread {th.get('id')} player id not in party: {x.get('pc')}")
    for r in doc.get("reveals", []) or []:
        for f in ("id", "title", "belief", "truth"):
            if not r.get(f):
                p.append(f"{name}: reveal {r.get('id', '?')} has no {f}")
    for e in doc.get("entries", []) or []:
        if e.get("kind") not in ("npc", "place", "faction", "creature", "item", "term"):
            p.append(f"{name}: glossary entry {e.get('title')} has an unknown kind")
    for n in doc.get("npcs", []) or []:
        if not n.get("looks"):
            p.append(f"{name}: cast NPC {n.get('name')} has no looks")
    for k, a in (doc.get("items") or {}).items():
        if not KEY.match(k):
            p.append(f"{name}: art key not lowercase-dash: {k}")
        if not re.match(r"^(/_blob/[A-Za-z0-9._-]+|https://\S+)$", str(a.get("url", ""))):
            p.append(f"{name}: art {k} url must be /_blob/... or https://")
        if not a.get("credit"):
            p.append(f"{name}: art {k} has no credit (say where it comes from)")
    return p


def main(argv):
    files, art, monsters_extra, party = [], None, [], None
    it = iter(argv)
    for a in it:
        if a == "--art":
            art = set((load(next(it)).get("items") or {}).keys())
        elif a == "--monsters":
            monsters_extra = [m.get("n") for m in load(next(it)).get("monsters", [])]
        elif a == "--party":
            party = {m.get("id") for m in load(next(it)).get("members", [])}
        else:
            files.append(a)
    if not files:
        print(__doc__)
        return 2
    monsters = {m["n"] for m in load(ROOT / "app" / "srd-monsters.json")} | set(monsters_extra)
    problems = []
    for f in files:
        doc = load(f)
        if "sections" in doc:
            problems += check_session(doc, f, art, monsters)
        else:
            problems += check_campaign(doc, f, art, party)
    for x in problems:
        print("-", x)
    print(f"{len(problems)} problem(s) in {len(files)} file(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
