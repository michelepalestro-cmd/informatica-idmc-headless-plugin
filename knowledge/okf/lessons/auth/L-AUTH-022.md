---
type: "IDMC Lesson"
title: "Mint a JWT at identity-service jwt/Token with IDS-SESSION-ID and the USER_SESSION cookie"
description: "`POST https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=<client>&nonce=<random>` (field scripts also append `&access_code=`) with headers `IDS-SESSION-ID: <sid>` and `Cookie: USER_SESSION…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-022"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mint a JWT at identity-service jwt/Token with IDS-SESSION-ID and the USER_SESSION cookie

`POST https://<domain>.informaticacloud.com/identity-service/api/v1/jwt/Token?client_id=<client>&nonce=<random>` (field scripts also append `&access_code=`) with headers `IDS-SESSION-ID: <sid>` and `Cookie: USER_SESSION=<sid>` and an empty body returns `jwt_token`, about 1,700 to 2,200 characters. A `GET` with the same query and `IDS-SESSION-ID` also minted (the CLAIRE and MCP shims). `<sid>` was the identity-service `sessionId` (documented) or the v3 login `sessionId` (proven); use a fresh nonce per request.

# Evidence

Catalog search returned 5,089 assets with the minted JWT (2026-09-24); JWT lengths 2,138-2,180 (2026-09-28)[^evidence]

[^evidence]: Field evidence
