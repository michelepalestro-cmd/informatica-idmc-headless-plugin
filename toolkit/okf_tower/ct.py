#!/usr/bin/env python3
"""ct.py: write Control Tower events, the record of what the agent did and why. Standard library only.

Events are appended to ~/.idmc_toolkit/tower/events.jsonl. The dashboard (tower.py) tails that file, so nothing is lost
when the dashboard is closed, and nothing here needs the network.

Agent-facing commands (the idmc-mp commands call these at every milestone):
  ct.py goal  "<what the user asked>"                         starts a new run
  ct.py plan  "<step 1>" "<step 2>" ...                        the steps the agent intends to take
  ct.py step  "<title>" --why "<reason>" [--lesson L-..]* [--call "<verb path>"] [--status running|ok|warn|fail]
              [--proof "<readback: ids, counts, runId>"] [--data '<json>']
  ct.py lesson L-CDI-020 [--why "<how it applies>"]           records that a lesson was consulted
  ct.py verify L-CDI-020 --evidence "<what proved it today>"  re-verifies a lesson (OKF verified + stale_after)
  ct.py done  "<summary>" [--status ok|fail]
  ct.py status                                                 the current run in one block of text

Hook-facing (wired in hooks/hooks.json, active only while a run is open):
  ct.py hook                                                   reads the Claude Code hook JSON on stdin
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import okf_lib  # noqa: E402

TOWER = okf_lib.HOME / "tower"
EVENTS = TOWER / "events.jsonl"
CURRENT = TOWER / "current_run.json"
SECRET_RE = re.compile(r"(?i)(password|passwd|pwd|secret|token|icSessionId|IDS-SESSION-ID|Authorization|sessionId|"
                       r"api[_-]?key|client_secret)(\"?\s*[:=]\s*\"?|(?<=Bearer)\s+|(?<=icSessionId)\s+)([^\s\"',}&]+)")
BEARER_RE = re.compile(r"(?i)\b(Bearer|Basic)\s+[A-Za-z0-9._~+/=-]{8,}")
LONG_TOKEN_RE = re.compile(r"\b[A-Za-z0-9!_\-.]{60,}\b")
HOST_RE = re.compile(r"https://[a-z0-9.-]+\.informaticacloud\.com")
IDMC_RE = re.compile(r"(/api/v2/[\w/{}.-]+|/saas/public/core/v3/[\w/{}.-]+|/public/core/v3/[\w/{}.-]+|"
                     r"/active-bpel/[\w/.-]+|/profiling-service/[\w/.-]+|/data360/[\w/.-]+|/mdm/[\w/.-]+)")


def redact(s: str, n: int = 600) -> str:
    s = BEARER_RE.sub(lambda m: m.group(1) + " ***", s or "")
    s = re.sub(r"(?i)(Authorization\"?\s*:\s*\"?)(?!Bearer|Basic)([^\s\"',}]+)", r"\1***", s)
    s = SECRET_RE.sub(lambda m: m.group(0) if m.group(3) == "***" else m.group(1) + m.group(2) + "***", s)
    s = LONG_TOKEN_RE.sub("***", s)
    s = HOST_RE.sub("https://<pod>.informaticacloud.com", s)
    return s if len(s) <= n else s[: n - 1] + "…"


def run_id() -> str | None:
    try:
        return json.loads(CURRENT.read_text(encoding="utf-8")).get("run")
    except Exception:
        return None


def emit(kind: str, title: str = "", **kw) -> dict:
    TOWER.mkdir(parents=True, exist_ok=True)
    ev = {"ts": okf_lib.iso(), "t": time.time(), "id": uuid.uuid4().hex[:12], "run": run_id(), "kind": kind,
          "title": redact(title, 300)}
    for k, v in kw.items():
        if v in (None, "", []):
            continue
        ev[k] = redact(v) if isinstance(v, str) else v
    lessons = set(ev.get("lessons") or []) | set(okf_lib.LESSON_RE.findall(title + " " + str(kw.get("why", ""))))
    if lessons:
        ev["lessons"] = sorted(lessons)
    with EVENTS.open("a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    return ev


def ask(title, detail="", risk="write", timeout=None, auto=False):
    """A human gate: show Approve / Reject in the Control Tower and wait for the click. Returns True if approved.
    auto=True (or IDMC_MP_AUTO_APPROVE=1) approves at once and records that it was automatic."""
    ev = emit("approval", title, detail=detail, risk=risk, status="running")
    if auto or os.environ.get("IDMC_MP_AUTO_APPROVE") == "1":
        emit("decision", f"Auto-approved: {title}", ref=ev["id"], decision="approve", by="process:auto", status="ok")
        return True
    print(f"WAITING FOR APPROVAL in the Control Tower (http://127.0.0.1:8765/#runs): {title}", flush=True)
    t0 = time.time()
    while timeout is None or time.time() - t0 < timeout:
        for ln in reversed(EVENTS.read_text(encoding="utf-8").splitlines()[-400:]):
            try:
                e = json.loads(ln)
            except json.JSONDecodeError:
                continue
            if e.get("kind") == "decision" and e.get("ref") == ev["id"]:
                return e.get("decision") == "approve"
        time.sleep(1)
    emit("decision", f"Timed out: {title}", ref=ev["id"], decision="reject", by="process:timeout", status="fail")
    return False


def cmd_goal(a):
    rid = time.strftime("%Y%m%d-%H%M%S")
    TOWER.mkdir(parents=True, exist_ok=True)
    CURRENT.write_text(json.dumps({"run": rid, "goal": a.text, "started": okf_lib.iso()}), encoding="utf-8")
    emit("goal", a.text)
    print(f"Control Tower run {rid} started. Dashboard: python tower.py  ->  http://127.0.0.1:8765/#runs")


def cmd_plan(a):
    emit("plan", "Plan", steps=[redact(s, 200) for s in a.steps])


def cmd_step(a):
    data = json.loads(a.data) if a.data else None
    emit("step", a.title, why=a.why, lessons=a.lesson or [], call=a.call, status=a.status, proof=a.proof, data=data)


def cmd_lesson(a):
    b = okf_lib.Bundle()
    for lid in a.ids:
        c = b.card(lid)
        if not c:
            emit("lesson", f"{lid} (not in the bundle)", lessons=[lid], status="warn", why=a.why)
            continue
        st = "warn" if c["freshness"] in ("stale", "malformed") or c["status"] != "stable" else "ok"
        emit("lesson", f"{lid} {c['title']}", lessons=[lid], why=a.why, status=st,
             trust=c["trust"], freshness=c["freshness"], lesson_status=c["status"])
        print(f"{lid}: {c['title']}\n  trust={c['trust']} freshness={c['freshness']} status={c['status']}"
              + (f" -> superseded by {c['superseded_by']}" if c.get("superseded_by") else "")
              + ("\n  STALE: re-probe in this org, then `ct.py verify " + lid + " --evidence ...`"
                 if c["freshness"] == "stale" else ""))


def cmd_verify(a):
    by = a.by or f"process:idmc-mp-agent"
    e = okf_lib.add_verification(a.id, by, a.evidence)
    c = okf_lib.Bundle().card(a.id)
    emit("verify", f"{a.id} re-verified", lessons=[a.id], proof=a.evidence, status="ok",
         trust=c and c["trust"], freshness=c and c["freshness"], by=by)
    print(json.dumps({"verified": e, "trust": c and c["trust"], "stale_after": c and c["stale_after"]}))


def cmd_done(a):
    emit("done", a.text, status=a.status)
    if CURRENT.exists():
        CURRENT.unlink()


def cmd_status(_):
    rid = run_id()
    if not rid:
        print("No open run.")
        return
    evs = [json.loads(x) for x in EVENTS.read_text(encoding="utf-8").splitlines() if x.strip()]
    evs = [e for e in evs if e.get("run") == rid and e["kind"] in ("goal", "step", "lesson", "verify", "done")]
    for e in evs[-25:]:
        print(f"{e['ts'][11:19]} {e['kind']:6} {e.get('status', ''):7} {e['title']}"
              + (f"  [{', '.join(e['lessons'])}]" if e.get("lessons") else ""))


# ------------------------------------------------------------------ Claude Code hook
def classify(cmd: str) -> tuple[str, str]:
    c = cmd.lower()
    if "lessons" in c and ("grep" in c or "okf.py" in c or "search" in c):
        return "lookup", "Looked up the lessons"
    if "check_login" in c or "/login" in c:
        return "auth", "Logged in / proved the org"
    m = IDMC_RE.search(cmd)
    if m:
        verb = next((v for v in ("DELETE", "PATCH", "PUT", "POST", "GET") if re.search(rf"\b{v}\b", cmd)), "")
        if not verb:
            verb = "POST" if re.search(r"-d |--data|json=|data=", cmd) else "GET"
        return "idmc", f"IDMC {verb} {m.group(1)}"
    if "mapgen" in c:
        return "build", "Mapping generator"
    if "salesforce" in c or "/services/data/" in c:
        return "salesforce", "Salesforce call"
    return "tool", ""


def cmd_hook(_):
    try:
        h = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        return
    if not run_id():
        return                      # only record while a Control Tower run is open
    ev = h.get("hook_event_name", "")
    tool = h.get("tool_name", "")
    if ev == "UserPromptSubmit":
        emit("prompt", redact(h.get("prompt", ""), 300))
        return
    if ev != "PostToolUse":
        return
    inp = h.get("tool_input") or {}
    resp = h.get("tool_response")
    out = resp if isinstance(resp, str) else json.dumps(resp)[:4000] if resp is not None else ""
    if tool == "Bash":
        cmd = inp.get("command", "")
        if "ct.py" in cmd and "tower" not in cmd:
            return                  # the agent's own explicit events are already recorded
        cat, title = classify(cmd)
        if cat == "tool" and not re.search(r"idmc|informatica|salesforce|mapgen|okf", cmd, re.I):
            return
        err = bool(re.search(r"\b(Traceback|HTTP Error [45]\d\d|\"error\"|FAILED|APP_\d{5}|IDS_\d{3})", out))
        cited = sorted(set(okf_lib.LESSON_RE.findall(out)))[:12]
        emit("tool", title or f"Ran {inp.get('description') or 'a command'}", tool=tool, cat=cat,
             call=redact(cmd, 400), status="fail" if err else "ok", output=redact(out[-800:], 800),
             lessons=cited, desc=inp.get("description"))
    elif tool.startswith("mcp__") and re.search(r"idmc|informatica|claire|salesforce|sobject", tool, re.I):
        emit("tool", f"MCP {tool.split('__')[-1]}", tool=tool, cat="mcp", call=redact(json.dumps(inp), 400),
             output=redact(out[-600:], 600), status="ok")
    elif tool in ("Read", "Grep") and re.search(r"idmc-mp|okf|lessons", json.dumps(inp), re.I):
        cited = sorted(set(okf_lib.LESSON_RE.findall(out)))[:12]
        if cited or tool == "Read":
            emit("tool", f"Read the KB: {Path(inp.get('file_path', inp.get('pattern', ''))).name}", tool=tool,
                 cat="lookup", lessons=cited, status="ok")


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("goal"); p.add_argument("text"); p.set_defaults(f=cmd_goal)
    p = sp.add_parser("plan"); p.add_argument("steps", nargs="+"); p.set_defaults(f=cmd_plan)
    p = sp.add_parser("step"); p.add_argument("title"); p.add_argument("--why"); p.add_argument("--lesson", action="append")
    p.add_argument("--call"); p.add_argument("--status", default="ok",
                                             choices=["running", "ok", "warn", "fail"])
    p.add_argument("--proof"); p.add_argument("--data"); p.set_defaults(f=cmd_step)
    p = sp.add_parser("lesson"); p.add_argument("ids", nargs="+"); p.add_argument("--why"); p.set_defaults(f=cmd_lesson)
    p = sp.add_parser("verify"); p.add_argument("id"); p.add_argument("--evidence", required=True)
    p.add_argument("--by"); p.set_defaults(f=cmd_verify)
    p = sp.add_parser("done"); p.add_argument("text"); p.add_argument("--status", default="ok"); p.set_defaults(f=cmd_done)
    p = sp.add_parser("status"); p.set_defaults(f=cmd_status)
    p = sp.add_parser("hook"); p.set_defaults(f=cmd_hook)
    a = ap.parse_args()
    try:
        a.f(a)
    except Exception as e:          # a hook must never break the user's session
        if a.cmd == "hook":
            return
        raise SystemExit(f"ct.py: {e}")


if __name__ == "__main__":
    main()
