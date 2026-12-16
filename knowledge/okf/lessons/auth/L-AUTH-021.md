---
type: "IDMC Lesson"
title: "Identity-service Login returns sessionId and orgId; CurrentUserInfo and Orgs read the identity"
description: "`POST https://<domain>.informaticacloud.com/identity-service/api/v1/Login`, `Content-Type: application/json`, body `{\"username\":\"<user>\",\"password\":\"<pw>\"}` returns `sessionId` and `orgId` (vendor-documented; a SAML var…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-021"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Identity-service Login returns sessionId and orgId; CurrentUserInfo and Orgs read the identity

`POST https://<domain>.informaticacloud.com/identity-service/api/v1/Login`, `Content-Type: application/json`, body `{"username":"<user>","password":"<pw>"}` returns `sessionId` and `orgId` (vendor-documented; a SAML variant exists). In July 2026 the same response carried roles, `effectivePrivileges` and `feature.<cap>.*` flags, the entitlement ground truth. `GET .../identity-service/api/v1/CurrentUserInfo` and `GET .../identity-service/api/v1/Orgs` returned 200 with the current identity and the org list.

# Evidence

200 live (2026-07-25); vendor Address Verification API guide[^evidence]

[^evidence]: Field evidence
