---
type: "IDMC Lesson"
title: "Mint the CDGC Bearer JWT from the identity service with client_id=cdlg_app"
description: "`POST https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=cdlg_app&nonce=<random>&access_code=` with headers `IDS-SESSION-ID: <sessionId>` and `Cookie: USER_SESSION=<sessionId>` and an empt…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-001"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mint the CDGC Bearer JWT from the identity service with client_id=cdlg_app

`POST https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=cdlg_app&nonce=<random>&access_code=` with headers `IDS-SESSION-ID: <sessionId>` and `Cookie: USER_SESSION=<sessionId>` and an empty body returns `{"jwt_token": "..."}` (about 2,100 characters). The session id is the v3 login `userInfo.sessionId` (or the identity-service `Login` sessionId). A JWT lives 30 minutes from grant while the identity session lasts hours, so cache the JWT for about 20 minutes and re-mint it on any 401. A GET form (`?client_id=<id>&nonce=<uuid>` with `IDS-SESSION-ID`) is also recorded; `client_id=idmc_api` is the value used for managed MCP servers.

# Evidence

Every catalog-source, glossary, link and scan call of a two-org rebuild used it (200s); search with it returned 5,089 assets[^evidence]

[^evidence]: Field evidence
