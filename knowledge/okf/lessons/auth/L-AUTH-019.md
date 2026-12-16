---
type: "IDMC Lesson"
title: "v2 login returns icSessionId and serverUrl; use serverUrl as the v2 base"
description: "`POST https://<domain>.informaticacloud.com/ma/api/v2/user/login`, `Content-Type: application/json`, body `{\"@type\":\"login\",\"username\":\"<user>\",\"password\":\"<pw>\"}` returns `icSessionId`, `serverUrl` (the pod base ending…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-019"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 login returns icSessionId and serverUrl; use serverUrl as the v2 base

`POST https://<domain>.informaticacloud.com/ma/api/v2/user/login`, `Content-Type: application/json`, body `{"@type":"login","username":"<user>","password":"<pw>"}` returns `icSessionId`, `serverUrl` (the pod base ending in `/saas`), `orgId` (the 6-character `<orgIdV2>`) and `orgName`. Call `<serverUrl>/api/v2/...` with header `icSessionId`, and use `serverUrl` as the base instead of assuming a pod.

# Evidence

200 on two orgs (2026-07-25); every v2 call of the September tooling (2026-09-28)[^evidence]

[^evidence]: Field evidence
