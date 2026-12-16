---
type: "IDMC Lesson"
title: "Prove which org you are in with a live read before any delete"
description: "Before a delete batch, read the org live: `GET /api/v2/org` (id and orgUUID) and the session-service user endpoint `/session-service/api/v1/session/User` (name and orgId; its exact host was not recorded), and make destr…"
tags: ["org-cleanup", "law"]
x-idmc-id: "L-CLEAN-001"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Prove which org you are in with a live read before any delete

Before a delete batch, read the org live: `GET /api/v2/org` (id and orgUUID) and the session-service user endpoint `/session-service/api/v1/session/User` (name and orgId; its exact host was not recorded), and make destructive scripts assert the expected org id before their first call. When two orgs are in play, pin the org explicitly in every script instead of relying on a default.

# Evidence

the owner stopped a cleanup to ask which org it targeted (2026-09-28)[^evidence]

[^evidence]: Field evidence
