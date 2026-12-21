---
type: "IDMC Lesson"
title: "Create groups and bind roles with POST /public/core/v3/userGroups; roles are role-id strings and cost nothing"
description: "`POST /public/core/v3/userGroups` with body `{\"name\":\"<group>\",\"roles\":[\"<roleId>\", ...]}` returns 200."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-060"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-25"}]
stale_after: "2026-11-22"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create groups and bind roles with POST /public/core/v3/userGroups; roles are role-id strings and cost nothing

`POST /public/core/v3/userGroups` with body `{"name":"<group>","roles":["<roleId>", ...]}` returns 200. Roles are plain role-id strings, not `[{"id":...}]` and not `roleIds`; guessed shapes silently dropped the role bindings, so read back with `GET /public/core/v3/userGroups?limit=200`. DELETE works; PUT and PATCH are untested. Groups and role bindings consume no seats and no IPU; only user seats are licensed.

# Evidence

200 live; guessed bodies silently dropped bindings (2026-07-04, 2026-07-25)[^evidence]

[^evidence]: Field evidence
