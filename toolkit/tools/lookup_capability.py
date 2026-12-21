#!/usr/bin/env python3
"""lookup_capability.py - map a user's intent to the curated operation record (skill, command, route, tools, risk).

    python3 toolkit/tools/lookup_capability.py --query "create mapping" [--limit 3] [--domain cdi]
    python3 toolkit/tools/lookup_capability.py --show cdi.mapping.create        # full record
    python3 toolkit/tools/lookup_capability.py --list                           # every id, one line each

Reads capabilities/capabilities.json only (standard library, offline, no network, no org). It returns candidates and the
rules that apply; it never executes anything. A weak or tied match says so: ask the user instead of guessing.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAPS = ROOT / "capabilities" / "capabilities.json"
STOP = {"a", "an", "the", "to", "of", "in", "on", "for", "and", "or", "my", "me", "i", "how", "do", "can", "is", "it", "with", "from"}


def load():
    return json.loads(CAPS.read_text(encoding="utf-8"))["operations"]


def toks(s):
    return [t for t in re.findall(r"[a-z0-9.]+", s.lower()) if t not in STOP]


def score(op, q, qt):
    s = 0.0
    ql = q.lower().strip()
    for it in op["intents"]:
        il = it.lower()
        if il == ql:
            s += 10
        elif il in ql or ql in il:
            s += 6
        s += 1.5 * len(set(toks(il)) & set(qt))
    hay = set(toks(op["id"].replace(".", " ") + " " + op["domain"] + " " + op["summary"] + " " + " ".join(op["lesson_tags"])))
    s += 0.5 * len(hay & set(qt))
    return s


def search(q, domain=None, limit=3):
    qt = toks(q)
    ranked = sorted(((score(o, q, qt), o) for o in load() if not domain or o["domain"] == domain), key=lambda x: (-x[0], x[1]["id"]))
    return [(s, o) for s, o in ranked[:limit] if s > 0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--query")
    ap.add_argument("--show")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--domain")
    ap.add_argument("--limit", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    ops = load()
    if a.list:
        for o in ops:
            print(f"{o['id']:34} {o['risk']:11} {o['summary'][:90]}")
        return 0
    if a.show:
        for o in ops:
            if o["id"] == a.show:
                print(json.dumps(o, indent=2, ensure_ascii=False))
                return 0
        print(f"no operation {a.show!r}; try --list", file=sys.stderr)
        return 2
    if not a.query:
        ap.print_help()
        return 2
    res = search(a.query, a.domain, min(max(a.limit, 1), 10))
    if a.json:
        print(json.dumps([{"score": s, **{k: o[k] for k in ("id", "summary", "risk", "approval", "skill", "command")}} for s, o in res], indent=1))
        return 0 if res else 1
    if not res:
        print("no match: ask the user what they want, or search knowledge/00-start-here/README.md")
        return 1
    for s, o in res:
        pref = next((r for r in o["routes"] if r.get("preferred")), o["routes"][0])
        print(f"{o['id']}  (score {s:g}, risk {o['risk']}, approval {o['approval']})")
        print(f"  {o['summary']}")
        print(f"  skill {o['skill']}  command {('/informatica-idmc-headless:' + o['command']) if o['command'] else '-'}  route {pref['kind']} [{pref['status']}]")
    if len(res) > 1 and res[0][0] == res[1][0]:
        print("\nTIE between the first matches: confirm with the user which operation they mean.")
    print(f"\nFull record: python3 toolkit/tools/lookup_capability.py --show {res[0][1]['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
