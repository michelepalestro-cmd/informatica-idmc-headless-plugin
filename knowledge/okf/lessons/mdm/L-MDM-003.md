---
type: "IDMC Lesson"
title: "Authenticate MDM calls with the identity three-header set; the JWT lives 30 minutes from grant"
description: "Log in with `POST https://<domain>.informaticacloud.com/identity-service/api/v1/Login` (`sessionId`, `orgId`), mint a JWT with `GET https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=cdlg_…"
tags: ["mdm", "route", "401"]
x-idmc-id: "L-MDM-003"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Authenticate MDM calls with the identity three-header set; the JWT lives 30 minutes from grant

Log in with `POST https://<domain>.informaticacloud.com/identity-service/api/v1/Login` (`sessionId`, `orgId`), mint a JWT with `GET https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=cdlg_app&nonce=<n>` and header `IDS-SESSION-ID: <sessionId>`, then send `Authorization: Bearer <jwt>`, `IDS-SESSION-ID: <sessionId>` and `X-INFA-ORG-ID: <orgIdV3>` on every MDM call; Bearer alone returns 401 on writes. The JWT expires 30 minutes after it is minted, whatever the activity: re-mint it from the cached identity session (about 0.5 s, no password) at about 25 minutes or on a 401. The MDM session itself times out after 30 minutes idle.

# Evidence

record ingest with this set (2026-07-08); MDM search with a cdlg_app JWT (2026-09-28)[^evidence]

[^evidence]: Field evidence
