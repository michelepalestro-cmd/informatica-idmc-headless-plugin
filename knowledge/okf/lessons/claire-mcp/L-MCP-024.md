---
type: "IDMC Lesson"
title: "Mint the identity JWT from a login session and cache both tiers"
description: "Get a session from POST `https://<domain>.informaticacloud.com/saas/public/core/v3/login` (userInfo.sessionId) or POST .../identity-service/api/v1/Login (read userInfo.sessionId, sessionId or session_id), then GET `http…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-024"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-21"}]
stale_after: "2027-01-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mint the identity JWT from a login session and cache both tiers

Get a session from POST `https://<domain>.informaticacloud.com/saas/public/core/v3/login` (userInfo.sessionId) or POST .../identity-service/api/v1/Login (read userInfo.sessionId, sessionId or session_id), then GET `https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=idmc_api&nonce=<fresh_uuid>` with IDS-SESSION-ID: `<sessionId>` to get jwt_token (about 2,100 characters); the documented form is a POST that also sends Cookie: `USER_SESSION=<sessionId>`. client_id=idmc_api worked for the managed MCP servers, cdlg_app for the CDGC API. The JWT lasts 30 minutes from grant and the identity session about 8 hours: cache both and re-mint the JWT from the session before expiry.

# Evidence

JWT minted and MCP calls returned 200 (2026-09-21); two-tier refresh in working shims[^evidence]

[^evidence]: Field evidence
