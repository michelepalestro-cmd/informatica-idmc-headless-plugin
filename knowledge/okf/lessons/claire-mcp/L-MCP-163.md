---
type: "IDMC Lesson"
title: "OAuth 2.1 server safety checks that look like failures: a wrong PKCE verifier is invalid_grant, and replaying a used code revokes that code's refresh token"
description: "A wrong code_verifier answers 400 invalid_grant, a replayed authorization code answers 400, and after a replay the refresh token issued from that code also answers 400 invalid_grant (the RFC 6749 4.1.2 token-family revo…"
tags: ["claire-mcp", "gotcha", "400"]
x-idmc-id: "L-MCP-163"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-15"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-15"}]
stale_after: "2027-04-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# OAuth 2.1 server safety checks that look like failures: a wrong PKCE verifier is invalid_grant, and replaying a used code revokes that code's refresh token

A wrong code_verifier answers 400 invalid_grant, a replayed authorization code answers 400, and after a replay the refresh token issued from that code also answers 400 invalid_grant (the RFC 6749 4.1.2 token-family revocation). Run the refresh grant BEFORE any replay test, and test a wrong verifier on a second code, otherwise a correct server looks broken. A request to the redirect URI carrying a code goes to whatever host is registered: use an https URI you control or http://127.0.0.1:<port> (the only http host allowed) and never point a test client at a third party's callback, because the code is delivered to it.

# Evidence

Proven 2026-12-15: wrong verifier 400, replay 400, refresh after replay 400 while refresh before replay 200, on one org; the UI text lists 'HTTP is only allowed for loopback addresses (127.0.0.1 or [::1])'[^evidence]

[^evidence]: Field evidence
