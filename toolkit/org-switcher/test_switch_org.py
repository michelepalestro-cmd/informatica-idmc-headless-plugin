#!/usr/bin/env python3
"""Tests for switch_org.py and the bridge's browser-login (PKCE) mode.

Run: python3 test_switch_org.py      (set ORG_SWITCHER_OFFLINE=1 to skip the [live] registry tests)
Unit tests need no I/O; [fs] tests use temp folders; [pkce] runs a fake IDMC (OAuth + MCP) on 127.0.0.1;
[live] tests call the public IDMC MCP registry and its unauthenticated OAuth discovery documents.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(os.path.dirname(HERE), "lib")
sys.path.insert(0, HERE)
sys.path.insert(0, LIB)
os.environ["IDMC_ORG_SWITCHER_HOME"] = tempfile.mkdtemp(prefix="org-switcher-home-")
import switch_org as so  # noqa: E402
import idmc_mcp_bridge as br  # noqa: E402

LIVE_DOMAIN = "dmp-us.informaticacloud.com"
PROFILE = {"description": "Test", "mcp_client_id": "CID", "mcp_base_url": "https://mcp.example.com/mcp-servers/public/",
           "mcp_contexts": ["jobmanagement", "auditmanagement"], "callback_port": 8898}


class Unit(unittest.TestCase):
    def test_selection(self):
        self.assertEqual(so.parse_selection("1, 3, 5", 10)[0], [1, 3, 5])
        self.assertEqual(so.parse_selection("1-3, 7, 9-10", 15)[0], [1, 2, 3, 7, 9, 10])
        self.assertEqual(so.parse_selection("1-5 3 4", 10)[0], [1, 2, 3, 4, 5])
        self.assertEqual(so.parse_selection("10 11 12", 20)[0], [10, 11, 12])
        self.assertEqual(so.parse_selection("0, 5, 100", 10)[1], [0, 100])

    def test_open_ports(self):
        ports = so.find_open_ports(5, 19810)
        self.assertEqual(len(set(ports)), 5)

    def test_split_contexts(self):
        s = [{"context": c, "url": "https://mcp.x/mcp-servers/public/" + c} for c in ("a", "b")]
        self.assertEqual(so.split_contexts(s), ("https://mcp.x/mcp-servers/public/", ["a", "b"]))
        with self.assertRaises(ValueError):
            so.split_contexts(s + [{"context": "c", "url": "https://mcp.y/other/c"}])

    def test_org_name_checked(self):
        with self.assertRaises(ValueError):
            so.org_dir("../escape")


class Fs(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix="org-switcher-test-")
        self.cfg = os.path.join(self.dir, "claude_desktop_config.json")
        self._orgs = so.ORGS_DIR
        so.ORGS_DIR = os.path.join(self.dir, "orgs")

    def tearDown(self):
        so.ORGS_DIR = self._orgs
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_env_file(self):
        p = so.write_org_env("my-org", dict(PROFILE, allow_writes=True))
        txt = open(p, encoding="utf-8").read()
        for line in ("IDMC_AUTH=pkce", "IDMC_CLIENT_ID=CID", "MCP_CONTEXTS=jobmanagement,auditmanagement",
                     "IDMC_CALLBACK_PORT=8898", "IDMC_MCP_ALLOW_WRITES=1"):
            self.assertIn(line, txt)
        env, problem = br.load_env(p)
        self.assertIsNone(problem)
        self.assertEqual(env["IDMC_AUTH"], "pkce")

    def test_apply_keeps_other_entries_and_replaces_mcp_remote(self):
        so._write_json(self.cfg, {"mcpServers": {
            "other": {"command": "uvx", "args": ["something"]},
            "idmc-a": {"command": "cmd", "args": ["/c", "npx", "-y", "mcp-remote", "https://mcp.x/a", "8898",
                                                  "--static-oauth-client-info", '{"client_id":"OLD"}']}}})
        removed = so.apply_profile(self.cfg, "my-org", dict(PROFILE, claire_agent={"username": "u", "password": "p"}))
        cfg = so._read_json(self.cfg)
        self.assertEqual(removed, ["idmc-a"])
        self.assertEqual(sorted(cfg["mcpServers"]), ["idmc", "other"])
        e = cfg["mcpServers"]["idmc"]
        self.assertEqual(e["command"], sys.executable)
        self.assertEqual(e["args"], [so.BRIDGE, "--env", so.env_path("my-org")])
        self.assertTrue(os.path.exists(so.BRIDGE))
        self.assertEqual(cfg["claireIDMCAgent"]["username"], "u")
        self.assertEqual(len([f for f in os.listdir(self.dir) if ".bak." in f]), 1)
        self.assertNotIn("npx", json.dumps(cfg))

    def test_apply_creates_missing_config(self):
        so.apply_profile(self.cfg, "my-org", PROFILE)
        self.assertIn("idmc", so._read_json(self.cfg)["mcpServers"])

    def test_detect_and_switch_back(self):
        profs = {"org-a": PROFILE, "org-b": PROFILE}
        self.assertIsNone(so.detect_current_org(profs, self.cfg))
        so.apply_profile(self.cfg, "org-a", PROFILE)
        self.assertEqual(so.detect_current_org(profs, self.cfg), "org-a")
        so.apply_profile(self.cfg, "org-b", PROFILE)
        self.assertEqual(so.detect_current_org(profs, self.cfg), "org-b")
        self.assertIsNone(so.detect_current_org({"org-a": PROFILE}, self.cfg))


# --- a fake IDMC: protected-resource + AS metadata + authorize + token + MCP, all on 127.0.0.1 ---

class FakeIdmc(BaseHTTPRequestHandler):
    codes, tokens, seen = {}, set(), []

    def _json(self, obj, status=200, headers=None):
        b = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def log_message(self, *a):
        pass

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path)
        base = "http://127.0.0.1:%d" % self.server.server_port
        if u.path.startswith("/.well-known/oauth-protected-resource/"):
            return self._json({"resource": base + u.path[len("/.well-known/oauth-protected-resource"):],
                               "authorization_servers": [base + "/authz"], "scopes_supported": ["mcp:tools:read"]})
        if u.path == "/authz/.well-known/oauth-authorization-server":
            return self._json({"authorization_endpoint": base + "/authz/authorize", "token_endpoint": base + "/authz/token",
                               "code_challenge_methods_supported": ["S256"]})
        if u.path == "/authz/authorize":
            q = dict(urllib.parse.parse_qsl(u.query))
            assert q["code_challenge_method"] == "S256" and q["client_id"] == "CID" and q["scope"] == "mcp:tools:read"
            code = "code-%d" % len(FakeIdmc.codes)
            FakeIdmc.codes[code] = (q["code_challenge"], q["resource"])
            self.send_response(302)
            self.send_header("Location", q["redirect_uri"] + "?" + urllib.parse.urlencode({"code": code, "state": q["state"]}))
            self.end_headers()
            return
        self._json({}, 404)

    def do_POST(self):
        import base64
        import hashlib
        u = urllib.parse.urlsplit(self.path)
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()
        if u.path == "/authz/token":
            f = dict(urllib.parse.parse_qsl(body))
            FakeIdmc.seen.append(f["grant_type"])
            if f["grant_type"] == "authorization_code":
                chal, res = FakeIdmc.codes.pop(f["code"])
                ok = base64.urlsafe_b64encode(hashlib.sha256(f["code_verifier"].encode()).digest()).rstrip(b"=").decode() == chal
                if not ok or res != f["resource"] or "client_secret" in f:
                    return self._json({"error": "invalid_grant"}, 400)
            tok = "at-%d" % len(FakeIdmc.tokens)
            FakeIdmc.tokens.add(tok)
            return self._json({"access_token": tok, "expires_in": 3600, "refresh_token": "rt-" + tok})
        if (self.headers.get("Authorization") or "")[7:] not in FakeIdmc.tokens:
            return self._json({"error": "unauthorized"}, 401)
        msg = json.loads(body)
        if msg.get("method") == "initialize":
            return self._json({"jsonrpc": "2.0", "id": msg["id"], "result": {}}, headers={"Mcp-Session-Id": "s1"})
        if msg.get("method") == "tools/list":
            return self._json({"jsonrpc": "2.0", "id": msg["id"], "result": {"tools": [
                {"name": "get_thing", "inputSchema": {"type": "object"}},
                {"name": "delete_thing", "inputSchema": {"type": "object"}}]}})
        if msg.get("method") == "tools/call":
            return self._json({"jsonrpc": "2.0", "id": msg["id"],
                               "result": {"content": [{"type": "text", "text": "ok " + u.path}]}})
        self.send_response(202)
        self.end_headers()


class Pkce(unittest.TestCase):
    def setUp(self):
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), FakeIdmc)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.dir = tempfile.mkdtemp(prefix="org-switcher-pkce-")
        self.env = os.path.join(self.dir, "mcp_client.env")
        port = so.find_open_ports(1, 19900)[0]
        with open(self.env, "w") as f:
            f.write("IDMC_AUTH=pkce\nIDMC_CLIENT_ID=CID\nMCP_BASE=http://127.0.0.1:%d/mcp-servers/public/\n"
                    "MCP_CONTEXTS=jobmanagement,auditmanagement\nIDMC_CALLBACK_PORT=%d\n" % (self.srv.server_port, port))
        os.chmod(self.env, 0o600)
        self._open = br.webbrowser.open
        br.webbrowser.open = lambda url: threading.Thread(target=lambda: urllib.request.urlopen(url, timeout=10).read(),
                                                          daemon=True).start()  # the "browser"
        FakeIdmc.seen.clear()

    def tearDown(self):
        br.webbrowser.open = self._open
        self.srv.shutdown()
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_login_list_call_then_cached_and_refreshed(self):
        b = br.Bridge(self.env)
        tools = {t["name"] for t in b.list_tools()}
        self.assertEqual(tools, {"idmc_mcp_status", "jobs_get_thing", "audit_get_thing"})  # write tool hidden
        self.assertEqual(FakeIdmc.seen.count("authorization_code"), 2)  # one sign-in per server
        res = b.call("jobs_get_thing", {})
        self.assertIn("/mcp-servers/public/jobmanagement", res["content"][0]["text"])
        store = json.load(open(self.env + ".tokens.json"))
        self.assertEqual(sorted(store), ["auditmanagement", "jobmanagement"])
        if os.name == "posix":
            self.assertEqual(os.stat(self.env + ".tokens.json").st_mode & 0o077, 0)
        # a new bridge (Claude Desktop restart / switching back): cached tokens, no browser
        br.webbrowser.open = lambda url: self.fail("browser opened although tokens were saved")
        b2 = br.Bridge(self.env, interactive=False)
        self.assertEqual(len(b2.list_tools()), 3)
        # expired access token -> refresh_token grant, still no browser
        for t in store.values():
            t["exp"] = 0
        json.dump(store, open(self.env + ".tokens.json", "w"))
        before = FakeIdmc.seen.count("refresh_token")
        self.assertEqual(len(br.Bridge(self.env, interactive=False).list_tools()), 3)
        self.assertEqual(FakeIdmc.seen.count("refresh_token") - before, 2)

    def test_not_signed_in_and_not_interactive(self):
        b = br.Bridge(self.env, interactive=False)
        self.assertEqual(len(b.list_tools()), 1)
        self.assertIn("not signed in", b.status())

    def test_bridge_cli_login(self):
        r = subprocess.run([sys.executable, "-c",
                            "import sys, threading, urllib.request; sys.path.insert(0, %r); import idmc_mcp_bridge as b;"
                            "b.webbrowser.open = lambda u: threading.Thread(target=lambda: urllib.request.urlopen(u).read(),"
                            " daemon=True).start(); sys.argv = ['x', '--env', %r, '--login']; sys.exit(b.main())" % (LIB, self.env)],
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("server jobmanagement: 2 tools", r.stdout)


class Story(Pkce):
    """US-21: a user with two orgs switches Claude Desktop A -> B -> A; the way back needs no browser."""

    def test_us21_switch_two_orgs_and_back(self):
        import contextlib
        import io
        home = os.path.join(self.dir, "home")
        cfg = os.path.join(self.dir, "claude_desktop_config.json")
        so._write_json(cfg, {"mcpServers": {
            "my-other-tool": {"command": "uvx", "args": ["x"]},
            "idmc-jobs": {"command": "cmd", "args": ["/c", "npx", "-y", "mcp-remote", "https://mcp.x/jobs", "8898"]}}})
        env = dict(l.split("=", 1) for l in open(self.env).read().split())
        saved = (so.MAIN_CONFIG, so.ORGS_DIR, so.PROFILES_PATH, so.login, so.find_data_config)
        so.MAIN_CONFIG, so.ORGS_DIR = cfg, os.path.join(home, "orgs")
        so.PROFILES_PATH, so.find_data_config = os.path.join(home, "org-profiles.json"), lambda: None
        browser = []
        real_open = br.webbrowser.open
        br.webbrowser.open = lambda url: (browser.append(url), real_open(url))
        so.login = lambda org: len(br.Bridge(so.env_path(org)).list_tools()) > 1
        try:
            base = {"mcp_client_id": "CID", "mcp_base_url": env["MCP_BASE"], "mcp_contexts": ["jobmanagement"]}
            so.save_profiles({"profiles": {"org-a": dict(base, description="Org A", callback_port=int(env["IDMC_CALLBACK_PORT"])),
                                           "org-b": dict(base, description="Org B", callback_port=int(env["IDMC_CALLBACK_PORT"]))}})
            profiles = so.load_profiles()["profiles"]
            with contextlib.redirect_stdout(io.StringIO()):
                so.switch_org("org-a", profiles, restart=False)
            self.assertEqual(len(browser), 1, "first visit to org-a signs in once")
            c = so._read_json(cfg)
            self.assertEqual(sorted(c["mcpServers"]), ["idmc", "my-other-tool"])
            self.assertNotIn("npx", json.dumps(c))
            self.assertEqual(so.detect_current_org(profiles, cfg), "org-a")
            with contextlib.redirect_stdout(io.StringIO()):
                so.switch_org("org-b", profiles, restart=False)
            self.assertEqual((so.detect_current_org(profiles, cfg), len(browser)), ("org-b", 2))
            with contextlib.redirect_stdout(io.StringIO()):
                so.switch_org("org-a", profiles, restart=False)
            self.assertEqual((so.detect_current_org(profiles, cfg), len(browser)), ("org-a", 2), "switching back: no browser")
            tools = br.Bridge(so.env_path("org-a"), interactive=False).list_tools()  # what Desktop sees after restart
            self.assertIn("jobs_get_thing", {t["name"] for t in tools})
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                so.list_orgs(profiles)
            self.assertRegex(out.getvalue(), r"\* org-a .*signed in")
            self.assertNotIn("CID", out.getvalue())
        finally:
            so.MAIN_CONFIG, so.ORGS_DIR, so.PROFILES_PATH, so.login, so.find_data_config = saved
            br.webbrowser.open = real_open


@unittest.skipIf(os.environ.get("ORG_SWITCHER_OFFLINE"), "offline")
class Live(unittest.TestCase):
    def test_registry_and_discovery(self):
        servers = so.fetch_mcp_servers(LIVE_DOMAIN)
        self.assertTrue(servers)
        base, ctxs = so.split_contexts(servers)
        self.assertTrue(base.startswith("https://mcp."))
        auth = br.PkceAuth({"IDMC_CLIENT_ID": "x", "IDMC_CALLBACK_PORT": "1"}, os.path.join(tempfile.mkdtemp(), "e"))
        meta = auth._discover(base + ctxs[0])
        self.assertTrue(meta["authorization_endpoint"].startswith("https://"))
        self.assertIn("mcp:tools:read", meta["scope"])
        print(f"\n    registry returned {len(servers)} servers; sign-in at {urllib.parse.urlsplit(meta['token_endpoint']).netloc}")

    def test_bad_domain_fails(self):
        with self.assertRaises(Exception):
            so.fetch_mcp_servers("invalid.example.invalid", timeout=10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
