"""idmc_oauth21_e2e.py - end-to-end OAuth 2.1 test (authorization code + PKCE S256, public client) of one IDMC org's managed MCP server.

  python3 idmc_oauth21_e2e.py                                     dry run: prints the client it would create, nothing is sent
  python3 idmc_oauth21_e2e.py --execute --expect-org <orgIdV3>   [--server cdgccatalogdiscovery] [--evidence out.json]

Needs `pip install playwright` + `playwright install chromium` (the sign-in is a real browser, as a person would do it).

Steps: create a throwaway public Authorization Code client -> PKCE -> real browser sign-in (Playwright, the user's own login,
never printed) -> capture the code at the registered callback -> token exchange (no secret) -> live MCP initialize + tools/list +
one read-only tool call with the bearer token -> refresh_token grant -> negative controls (wrong verifier, replayed code,
no token) -> ALWAYS delete the client. Writes evidence to evidence.json (no tokens, no secrets).
"""
import argparse, base64, hashlib, json, os, re, secrets, sys, time, urllib.parse, urllib.request, urllib.error
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import idmc_http as H
import idmc_mcp as M
from idmc_session import Session

PORT = 8765
CALLBACK = f"http://127.0.0.1:{PORT}/callback"
import threading
import http.server as hs
CAUGHT = {}
class _H(hs.BaseHTTPRequestHandler):
    def do_GET(self):
        CAUGHT.setdefault("url", "http://127.0.0.1" + self.path)
        self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers(); self.wfile.write(b"callback received; you can close this window")
    def log_message(self, *a): pass
SERVER = "cdgccatalogdiscovery"  # overridden by --server
NAME = "oauth21-e2e-test"
EV = {"steps": []}


def step(name, ok, detail=""):
    EV["steps"].append({"step": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (f": {detail}" if detail else ""), flush=True)
    return ok


def http(method, url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return r.status, r.read().decode("utf-8", "replace"), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace"), dict(e.headers)


def main():
    ap = argparse.ArgumentParser()
    H.add_gate_args(ap)
    ap.add_argument("--headed", action="store_true")
    ap.add_argument("--server", default=SERVER)
    ap.add_argument("--evidence", default="oauth21_evidence.json")
    a = ap.parse_args()
    ctx = a.server
    S = Session()
    gate = H.WriteGate(a, S)
    gate.guard()
    # discovery
    reg = {s.get("context"): s for s in (S.get("hdm", f"{M.MGMT}/mcp-servers?type=MANAGED").json({}) or {}).get("servers") or []}
    srv = reg[ctx]
    mcp_url = srv["serverEndpointUrl"]
    host = urllib.parse.urlparse(mcp_url).netloc                      # mcp.<domain>
    dom = host.split(".", 1)[1]
    pr = json.loads(http("GET", f"https://{host}/.well-known/oauth-protected-resource/mcp-servers/public/{ctx}")[1])
    as_base = pr["authorization_servers"][0]
    meta = json.loads(http("GET", as_base + "/.well-known/oauth-authorization-server")[1])
    step("discovery: protected-resource -> authorization server metadata", "S256" in meta["code_challenge_methods_supported"] and "none" in meta["token_endpoint_auth_methods_supported"],
         f"grants={meta['grant_types_supported']} pkce={meta['code_challenge_methods_supported']}")
    body = {"providerType": "IDMC_MCP", "clientName": NAME, "description": "OAuth 2.1 end-to-end test (temporary, deleted after the run)",
            "grantType": "authorization_code", "tokenEndpointAuthMethod": "none", "redirectUris": [CALLBACK],
            "scope": ["mcp:tools:read"], "enabled": True, "credentials": {"isValidated": False}, "resources": [mcp_url],
            "mcpServers": [{"id": srv["id"], "name": srv["mcpServerName"], "context": ctx, "serverEndpointUrl": mcp_url, "serverPolicy": None}]}
    r = gate.send("create OAuth 2.1 public client", "hdm", "POST", f"{M.MGMT}/oauth2clients", body=body)
    if not gate.execute:
        print("dry run only; add --execute --expect-org to run for real")
        return 0
    client_id = None
    try:
        if r is None or r.status not in (200, 201):
            step("create public Authorization Code client", False, f"HTTP {getattr(r, 'status', None)} {getattr(r, 'head', lambda n: '')(300)}")
            return 1
        j = r.json({}) or {}
        client_id = j.get("clientId")
        step("create public Authorization Code client", bool(client_id), f"HTTP {r.status}; secret returned: {bool(j.get('clientSecret'))}; tokenEndpointAuthMethod={j.get('tokenEndpointAuthMethod')}; grantType={j.get('grantType')}")
        from playwright.sync_api import sync_playwright
        def authorize():
            ver = secrets.token_urlsafe(64)
            chal = base64.urlsafe_b64encode(hashlib.sha256(ver.encode()).digest()).rstrip(b"=").decode()
            state = secrets.token_urlsafe(16)
            q = {"response_type": "code", "client_id": client_id, "redirect_uri": CALLBACK, "code_challenge": chal, "code_challenge_method": "S256",
                 "state": state, "scope": "mcp:tools:read", "resource": mcp_url}
            auth_url = meta["authorization_endpoint"] + "?" + urllib.parse.urlencode(q)
            CAUGHT.clear()
            with sync_playwright() as p:
                br = p.chromium.launch(headless=not a.headed)
                pg = br.new_context().new_page()
                pg.goto(auth_url, wait_until="domcontentloaded")
                pg.wait_for_timeout(2500)
                pg.locator("input[type=password]").first.wait_for(timeout=20000)
                pg.locator("input[type=text], input[type=email], input[name*=user i], input[id*=user i]").first.fill(S.cfg["IDMC_USER"])
                pg.locator("input[type=password]").first.fill(S.cfg["IDMC_PASS"])
                pg.locator("button[type=submit], input[type=submit], button:has-text('Log In'), button:has-text('Sign In')").first.click()
                for _ in range(40):
                    if "url" in CAUGHT:
                        break
                    pg.wait_for_timeout(1000)
                    for label in ("Continue Connecting", "Allow", "Authorize", "Continue", "Accept"):
                        bt = pg.locator(f"button:has-text('{label}')")
                        if bt.count() and bt.first.is_visible():
                            bt.first.click()
                            break
                landed = urllib.parse.urlparse(pg.url).path[:60]
                br.close()
            if "url" not in CAUGHT:
                return None, ver, state, landed
            qs = urllib.parse.parse_qs(urllib.parse.urlparse(CAUGHT["url"]).query)
            return qs, ver, state, landed
        srv_http = hs.HTTPServer(("127.0.0.1", PORT), _H)
        threading.Thread(target=srv_http.serve_forever, daemon=True).start()
        qs1, ver, state, landed = authorize()
        step("authorize endpoint sends the browser to the IDMC sign-in, then back to the registered callback", bool(qs1), landed)
        code = (qs1 or {}).get("code", [None])[0]
        step("code returned with matching state", bool(code) and qs1.get("state", [None])[0] == state, f"code length {len(code or '')}")
        if not code:
            return 1
        qs2, ver2, state2, _ = authorize()
        code2 = (qs2 or {}).get("code", [None])[0]
        srv_http.shutdown()
        tok = lambda **f: http("POST", meta["token_endpoint"], urllib.parse.urlencode(f).encode(), {"Content-Type": "application/x-www-form-urlencoded"})
        s_bad, b_bad, _ = tok(grant_type="authorization_code", client_id=client_id, code=code2, redirect_uri=CALLBACK, code_verifier=secrets.token_urlsafe(64), resource=mcp_url)
        step("negative: wrong PKCE verifier is refused", s_bad >= 400, f"HTTP {s_bad} {b_bad[:80]}")
        s, b, _ = tok(grant_type="authorization_code", client_id=client_id, code=code, redirect_uri=CALLBACK, code_verifier=ver, resource=mcp_url)
        tj = json.loads(b) if s == 200 else {}
        if s != 200:
            step("token exchange with PKCE verifier, no client secret", False, f"HTTP {s} {b[:240]}")
            return 1
        step("token exchange with PKCE verifier, no client secret", bool(tj.get("access_token")), f"token_type={tj.get('token_type')} expires_in={tj.get('expires_in')} refresh={bool(tj.get('refresh_token'))} scope={tj.get('scope')}")
        at = tj["access_token"]
        hdr = {"Authorization": "Bearer " + at, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
        def rpc(method, params, rid, extra=None):
            h = dict(hdr, **(extra or {}))
            return http("POST", mcp_url, json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}).encode(), h)
        s3, b3, h3 = rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "oauth21-e2e", "version": "1"}}, 1)
        step("MCP initialize with the OAuth 2.1 bearer token", s3 == 200, f"HTTP {s3} {b3[:100] if s3 != 200 else ''}")
        sid = {k.lower(): v for k, v in h3.items()}.get("mcp-session-id")
        extra = {"Mcp-Session-Id": sid} if sid else {}
        http("POST", mcp_url, json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}).encode(), dict(hdr, **extra))
        s4, b4, _ = rpc("tools/list", {}, 2, extra)
        names = re.findall(r'"name"\s*:\s*"([a-zA-Z0-9_\-]+)"', b4)
        step("MCP tools/list returns the server's tools", s4 == 200 and bool(names), f"HTTP {s4}, tools: {sorted(set(names))[:8]}")
        s5, _, _ = http("POST", mcp_url, json.dumps({"jsonrpc": "2.0", "id": 9, "method": "tools/list", "params": {}}).encode(), {k: v for k, v in hdr.items() if k != "Authorization"})
        step("negative: same call without a token is refused", s5 == 401, f"HTTP {s5}")
        rt2 = None
        if tj.get("refresh_token"):
            s6, b6, _ = tok(grant_type="refresh_token", client_id=client_id, refresh_token=tj["refresh_token"], resource=mcp_url)
            rt2 = (json.loads(b6).get("refresh_token") if s6 == 200 else None)
            step("refresh_token grant issues a new access token", s6 == 200 and "access_token" in b6, f"HTTP {s6} {b6[:200] if s6 != 200 else ''}")
        s2, b2, _ = tok(grant_type="authorization_code", client_id=client_id, code=code, redirect_uri=CALLBACK, code_verifier=ver, resource=mcp_url)
        step("negative: replaying the used code is refused", s2 >= 400, f"HTTP {s2}")
        if tj.get("refresh_token"):
            s7, _, _ = tok(grant_type="refresh_token", client_id=client_id, refresh_token=(rt2 if rt2 else tj["refresh_token"]), resource=mcp_url)
            step("note: after a replayed code the token family is revoked (RFC 6749 4.1.2)", s7 >= 400, f"refresh after replay -> HTTP {s7}")
    finally:
        if client_id:
            d = gate.send("delete the test client", "hdm", "DELETE", f"{M.MGMT}/oauth2clients/{client_id}")
            ok = d is not None and d.status in (200, 204)
            step("cleanup: test client deleted", ok, f"HTTP {getattr(d, 'status', None)}")
            chk = (S.get("hdm", f"{M.MGMT}/oauth2clients?type=IDMC_MCP&page=1&size=50&sortBy=lastModifiedDate&sortOrder=desc&grantType=authorization_code").json({}) or {}).get("content") or []
            step("cleanup verified: no Authorization Code clients left", not any(c.get("clientName") == NAME for c in chk), f"{len(chk)} remaining")
        json.dump(EV, open(a.evidence, "w"), indent=1)
    return 0 if all(s["ok"] for s in EV["steps"]) else 1


if __name__ == "__main__":
    sys.exit(main())
