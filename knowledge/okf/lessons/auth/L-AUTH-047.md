---
type: "IDMC Lesson"
title: "Prove which org the session is in with a live read before any destructive call"
description: "Before any delete or import, read the org live and compare it with the intended one: `GET /session-service/api/v1/session/User` returns `name` and `orgId` (its host was not recorded), and `GET /api/v2/org` returns `id`…"
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-047"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove which org the session is in with a live read before any destructive call

Before any delete or import, read the org live and compare it with the intended one: `GET /session-service/api/v1/session/User` returns `name` and `orgId` (its host was not recorded), and `GET /api/v2/org` returns `id` and `orgUUID`. Destructive scripts assert the expected id (`GET /api/v2/org` must return `id == <orgIdV2>`) before their first write and print a receipt line with user, org name, v2 id and pod. When someone asks mid-run which org is being changed, this read is the answer.

# Evidence

Cleanup receipts began with the live user/org/pod read (2026-09-28)[^evidence]

[^evidence]: Field evidence
