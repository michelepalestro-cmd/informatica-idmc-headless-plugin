---
type: "IDMC Lesson"
title: "v3 login returns the session, the 22-character org id and the pod base URL"
description: "`POST https://<domain>.informaticacloud.com/saas/public/core/v3/login`, `Content-Type: application/json`, body `{\"username\":\"<user>\",\"password\":\"<pw>\"}` returns 200 with `userInfo.sessionId`, `userInfo.id`, `userInfo.na…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-018"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 login returns the session, the 22-character org id and the pod base URL

`POST https://<domain>.informaticacloud.com/saas/public/core/v3/login`, `Content-Type: application/json`, body `{"username":"<user>","password":"<pw>"}` returns 200 with `userInfo.sessionId`, `userInfo.id`, `userInfo.name`, `userInfo.orgId` (the 22-character `<orgIdV3>`), `userInfo.orgName` and `products[].baseApiUrl` (`https://<pod>.<domain>.informaticacloud.com/saas`). Send the session as `INFA-SESSION-ID` on `/public/core/v3/*` and on `<pod>-cai`, and take the API base from `baseApiUrl`, never from a guessed pod. Use this v3 session where a plane rejects the v2 id (the profiling service on some pods, the MCP asset-management service).

# Evidence

Used for every migration, CDGC, MCP and profiling call of a September org move (2026-09-28)[^evidence]

[^evidence]: Field evidence
