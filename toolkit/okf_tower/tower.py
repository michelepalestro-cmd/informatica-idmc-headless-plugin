#!/usr/bin/env python3
"""tower.py: the IDMC MP Control Tower, a local live dashboard of what the agent is doing and why.

    python tower.py [--port 8765] [--open]

Runs on 127.0.0.1 only, standard library only. Reads ~/.idmc_toolkit/tower/events.jsonl (written by ct.py and the
plugin hooks) and the OKF lesson bundle (okf_lib). Every step links to the lessons it relied on, with each lesson's
OKF trust tier and freshness; a reviewer can confirm a lesson from the page, which records a `human:` verification.
"""
from __future__ import annotations

import argparse
import getpass
import json
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ct  # noqa: E402
import okf_lib  # noqa: E402

PAGE = Path(__file__).resolve().parent / "tower.html"
_bundle = {"b": None, "t": 0.0}
_lock = threading.Lock()


def bundle() -> okf_lib.Bundle:
    with _lock:
        v = okf_lib.VERIF.stat().st_mtime if okf_lib.VERIF.exists() else 0
        if _bundle["b"] is None or v > _bundle["t"]:
            _bundle["b"], _bundle["t"] = okf_lib.Bundle(), v
        return _bundle["b"]


SIM_RUNS: set = set()      # rehearsal runs (simulated): never shown, the tower shows real work only


def _is_sim(e: dict) -> bool:
    if e.get("run") in SIM_RUNS:
        return True
    t = (e.get("title") or "").lower()
    if e.get("kind") == "goal" and (t.startswith("rehearsal") or "simulated" in t):
        SIM_RUNS.add(e.get("run"))
        return True
    return False


def read_events(since: int = 0) -> tuple[list[dict], int]:
    if not ct.EVENTS.exists():
        return [], 0
    data = ct.EVENTS.read_bytes()
    if since > len(data):
        since = 0
    out = []
    for ln in data[since:].decode("utf-8", "replace").splitlines():
        try:
            e = json.loads(ln)
        except json.JSONDecodeError:
            continue
        if not _is_sim(e):
            out.append(e)
    return out, len(data)


class H(BaseHTTPRequestHandler):
    server_version = "IDMCMPTower/1"

    def log_message(self, *a):
        pass

    def _send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else (json.dumps(body, ensure_ascii=False, default=str).encode()
                                                   if ctype == "application/json" else body.encode())
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def _walk(self, rel):
        """Serve a static walkthrough folder (TOWER_WALK_DIR) under /walk/. Read-only, no path escape."""
        import os
        base = os.environ.get("TOWER_WALK_DIR", "")
        if not base or not Path(base).is_dir():
            # built-in live walkthrough: pipeline steps from IDMC + before/after from Salesforce field history
            if rel in ("", "index.html"):
                return self._send(200, (PAGE.parent / "walk_live.html").read_bytes(), "text/html")
            return self._send(404, b"not found", "text/plain")
        root = Path(base).resolve()
        f = (root / rel).resolve()
        if root not in f.parents and f != root or not f.is_file():
            return self._send(404, b"not found", "text/plain")
        ct = {".html": "text/html", ".js": "application/javascript", ".css": "text/css", ".json": "application/json"}.get(f.suffix, "application/octet-stream")
        return self._send(200, f.read_bytes(), ct)

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        p = u.path
        if p == "/walk" or p.startswith("/walk/"):
            return self._walk(p[len("/walk"):].lstrip("/") or "index.html")
        if p in ("/pipeline", "/pipeline.html"):
            return self._send(200, PAGE.read_bytes(), "text/html")
        if p in ("/", "/index.html", "/org", "/org.html"):
            return self._send(200, (PAGE.parent / "org.html").read_bytes(), "text/html")
        if p == "/api/walk/pipelines":
            import walk_live as WL
            try:
                return self._send(200, WL.pipelines())
            except Exception as ex:
                return self._send(200, {"error": str(ex)})
        if p == "/api/walk/run":
            import walk_live as WL
            one = lambda k: q.get(k, [""])[0]
            try:
                return self._send(200, WL.walk(one("name"), one("start"), one("end")))
            except Exception as ex:
                return self._send(200, {"error": str(ex)})
        if p == "/api/org":
            import org_view
            return self._send(200, org_view.get_all(force=q.get("refresh", ["0"])[0] == "1"))
        if p.startswith("/api/catalog/"):
            import catalog_view as CV
            one = lambda k: q.get(k, [""])[0]
            sub = p.rsplit("/", 1)[1]
            if sub == "summary":
                return self._send(200, CV.summary(force=one("refresh") == "1"))
            if sub == "search":
                return self._send(200, CV.search(one("q"), one("kind") or None))
            if sub == "asset":
                return self._send(200, CV.asset(one("id")))
            if sub == "resolve":
                return self._send(200, CV.resolve(one("loc")))
            if sub == "term":
                return self._send(200, CV.term_assets(one("id")))
            if sub == "e2e":
                import lineage_e2e as LE
                return self._send(200, LE.get(force=one("refresh") == "1"))
            if sub == "chain":
                import lineage_e2e as LE
                return self._send(200, LE.chain(one("loc")))
            if sub == "index":
                return self._send(200, {"state": CV._idx["state"], "count": len(CV._idx["items"]), "error": CV._idx["error"]})
        if p == "/api/events":
            ev, pos = read_events(int(q.get("since", ["0"])[0]))
            return self._send(200, {"events": ev, "pos": pos})
        if p == "/api/stream":
            return self.stream(int(q.get("since", ["0"])[0]))
        if p.startswith("/api/lesson/"):
            c = bundle().card(p.rsplit("/", 1)[1])
            return self._send(200 if c else 404, c or {"error": "not in the bundle"})
        if p == "/api/search":
            return self._send(200, bundle().search(q.get("q", [""])[0], 12))
        if p == "/api/okf":
            return self._send(200, bundle().stats())
        if p == "/api/graph":
            ids = [x for x in q.get("ids", [""])[0].split(",") if x]
            return self._send(200, self.graph(ids))
        return self._send(404, {"error": "no such path"})

    def do_POST(self):
        u = urlparse(self.path)
        n = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(n) or b"{}")
        if self.headers.get("Origin") not in (None, f"http://127.0.0.1:{self.server.server_port}",
                                              f"http://localhost:{self.server.server_port}"):
            return self._send(403, {"error": "local page only"})
        if u.path == "/api/decide":
            ref, dec = body.get("ref", ""), body.get("decision")
            if dec not in ("approve", "reject"):
                return self._send(400, {"error": "decision must be approve or reject"})
            evs, _ = read_events(0)
            ap = next((e for e in evs if e.get("id") == ref and e.get("kind") == "approval"), None)
            if not ap:
                return self._send(404, {"error": "no such approval"})
            if any(e.get("kind") == "decision" and e.get("ref") == ref for e in evs):
                return self._send(409, {"error": "already decided"})
            by = "human:" + getpass.getuser()
            ct.emit("decision", ("Approved: " if dec == "approve" else "Rejected: ") + ap["title"], ref=ref,
                    decision=dec, by=by, status="ok" if dec == "approve" else "fail")
            return self._send(200, {"ok": True})
        if u.path == "/api/confirm":
            lid = body.get("id", "")
            if not bundle().get(lid):
                return self._send(404, {"error": "not in the bundle"})
            by = "human:" + (body.get("by") or getpass.getuser())
            okf_lib.add_verification(lid, by, body.get("evidence") or "confirmed in the Control Tower")
            c = bundle().card(lid)
            ct.emit("verify", f"{lid} confirmed by a reviewer", lessons=[lid], status="ok", by=by,
                    trust=c["trust"], freshness=c["freshness"])
            return self._send(200, c)
        return self._send(404, {"error": "no such path"})

    def graph(self, ids):
        b = bundle()
        nodes, edges = {}, []
        for lid in ids:
            c = b.card(lid)
            if not c:
                continue
            nodes[lid] = {"id": lid, "title": c["title"], "trust": c["trust"], "freshness": c["freshness"],
                          "status": c["status"], "cited": True}
            for t in c["links"][:8]:
                d = b.card(t)
                if d:
                    nodes.setdefault(t, {"id": t, "title": d["title"], "trust": d["trust"],
                                         "freshness": d["freshness"], "status": d["status"], "cited": False})
                    edges.append([lid, t])
            if c.get("superseded_by"):
                t = Path(c["superseded_by"]).stem
                d = b.card(t)
                if d:
                    nodes.setdefault(t, {"id": t, "title": d["title"], "trust": d["trust"],
                                         "freshness": d["freshness"], "status": d["status"], "cited": False})
                    edges.append([lid, t])
        return {"nodes": list(nodes.values()), "edges": edges}

    def stream(self, pos):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            beat = 0
            while True:
                ev, new = read_events(pos)
                if new != pos:
                    pos = new
                    self.wfile.write(f"data: {json.dumps({'events': ev, 'pos': pos}, default=str)}\n\n".encode())
                    self.wfile.flush()
                beat += 1
                if beat % 30 == 0:
                    self.wfile.write(b": ping\n\n")
                    self.wfile.flush()
                time.sleep(0.5)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            return


# ------------------------------------------------------------------ live change watcher
LIC_CFG = okf_lib.HOME / "lic" / "config.json"


def _emit_change(title, **kw):
    run = ct.run_id() or "live-changes"
    ev = ct.emit("change", title, **kw)
    if ev.get("run") is None:                       # no open run: keep changes in their own lane
        lines = ct.EVENTS.read_text(encoding="utf-8").splitlines()
        ev["run"] = run
        lines[-1] = json.dumps(ev, ensure_ascii=False)
        ct.EVENTS.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _rows(p):
    import csv
    try:
        with open(p, encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    except Exception:
        return None


def _key(r):
    return (r.get("Id") or "").strip() or (r.get("Email") or "").strip().lower()


def watch_files(stop):
    """Any edit to a CSV in the play's local folder -> a 'change' event listing the changed values."""
    seen = {}
    while not stop.is_set():
        try:
            cfg = json.loads(LIC_CFG.read_text(encoding="utf-8")) if LIC_CFG.is_file() else {}
            d = Path(cfg.get("local_dir") or "")
            if d.is_dir():
                for p in d.glob("*.csv"):
                    m = p.stat().st_mtime
                    old = seen.get(p.name)
                    if old and old[0] == m:
                        continue
                    rows = _rows(p)
                    if rows is None:
                        continue
                    if old:
                        before = {_key(r): r for r in old[1]}
                        after = {_key(r): r for r in rows}
                        diff = []
                        for k, r in after.items():
                            b = before.get(k)
                            if b is None:
                                diff.append({"Contact": f"{r.get('FirstName', '')} {r.get('LastName', '')}".strip() or k,
                                             "Field": "(new row)", "Was": "", "Now": r.get("Email", "")})
                                continue
                            for f, v in r.items():
                                if (b.get(f) or "") != (v or ""):
                                    diff.append({"Contact": f"{r.get('FirstName', '')} {r.get('LastName', '')}".strip(),
                                                 "Field": f, "Was": b.get(f) or "", "Now": v or ""})
                        for k in before.keys() - after.keys():
                            diff.append({"Contact": k, "Field": "(row removed)", "Was": "", "Now": ""})
                        if diff:
                            _emit_change(f"You changed {p.name}: {len(diff)} value(s)", where="your PC",
                                         data={"table": diff[:25], "cols": ["Contact", "Field", "Was", "Now"]},
                                         status="warn")
                    seen[p.name] = (m, rows)
        except Exception as e:  # never let the watcher kill the dashboard
            print("file watcher:", e, flush=True)
        stop.wait(2)


def watch_idmc(stop, every=20):
    """Any save in the play's IDMC folder (mapping, task, rule, connection) -> a 'change' event."""
    try:
        kb = Path(__file__).resolve().parents[1]
        sys.path.insert(0, str(kb / "lib"))
        import idmc_session as S
        import urllib.parse
    except Exception as e:
        print("IDMC watcher off:", e, flush=True)
        return
    ses, seen = None, None
    while not stop.is_set():
        try:
            cfg = json.loads(LIC_CFG.read_text(encoding="utf-8")) if LIC_CFG.is_file() else {}
            if cfg.get("project"):
                ses = ses or S.Session()
                loc = f"{cfg['project']}/{cfg.get('folder', '')}".rstrip("/")
                q = urllib.parse.quote(f"location=='{loc}'")
                objs = (ses.get("v3", f"/public/core/v3/objects?q={q}&limit=200").json({}) or {}).get("objects", [])
                cur = {o["id"]: o for o in objs}
                if seen is not None:
                    for i, o in cur.items():
                        p = seen.get(i)
                        if p is None:
                            _emit_change(f"IDMC: new {o.get('type')} {o.get('path', '').split('/')[-1]}",
                                         where="IDMC", status="warn", by=o.get("updatedBy"))
                        elif p.get("updateTime") != o.get("updateTime"):
                            _emit_change(f"IDMC: {o.get('type')} {o.get('path', '').split('/')[-1]} was changed",
                                         where="IDMC", status="warn", by=o.get("updatedBy"),
                                         proof=f"saved {o.get('updateTime')} by {o.get('updatedBy')}")
                    for i in seen.keys() - cur.keys():
                        _emit_change(f"IDMC: {seen[i].get('type')} {seen[i].get('path', '').split('/')[-1]} was deleted",
                                     where="IDMC", status="warn")
                seen = cur
        except SystemExit:
            print("IDMC watcher: login problem; stopped (no retry, to avoid a lockout)", flush=True)
            return
        except Exception as e:
            print("IDMC watcher:", e, flush=True)
        stop.wait(every)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--open", action="store_true")
    ap.add_argument("--no-watch", action="store_true", help="do not watch the local folder and the IDMC folder")
    a = ap.parse_args()
    ct.TOWER.mkdir(parents=True, exist_ok=True)
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), H)
    srv.daemon_threads = True
    url = f"http://127.0.0.1:{a.port}"
    print(f"IDMC MP Control Tower on {url}  (events: {ct.EVENTS})", flush=True)
    stop = threading.Event()
    if not a.no_watch:
        threading.Thread(target=watch_files, args=(stop,), daemon=True).start()
        threading.Thread(target=watch_idmc, args=(stop,), daemon=True).start()
    if a.open:
        threading.Timer(0.6, lambda: webbrowser.open(url + "#runs")).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
