---
type: "IDMC Lesson"
title: "Create a user with POST /public/core/v3/users: the key is name, groups are plain id strings"
description: "`POST https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/users` with header `INFA-SESSION-ID` and body `{\"name\":\"<login>\",\"firstName\":\"...\",\"lastName\":\"...\",\"email\":\"...\",\"groups\":[\"<groupId>\"]}` returns 20…"
tags: ["auth", "route", "400"]
x-idmc-id: "L-AUTH-057"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a user with POST /public/core/v3/users: the key is name, groups are plain id strings

`POST https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/users` with header `INFA-SESSION-ID` and body `{"name":"<login>","firstName":"...","lastName":"...","email":"...","groups":["<groupId>"]}` returns 201. The identity key is `name` (`userName` returns `400 V3API_007`); `groups` is a list of plain id strings, not `[{"id":...}]` objects and not `userGroupIds`; the body needs at least one role or group (a name-only body returns `V3API_IDSError_033`). Read back with `GET /public/core/v3/users`.

# Evidence

201 live; 400 V3API_007 on userName (2026-07-05, 2026-07-25)[^evidence]

[^evidence]: Field evidence
