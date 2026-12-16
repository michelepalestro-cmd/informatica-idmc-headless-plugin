---
type: "IDMC Lesson"
title: "Establish org, pod and domain from the login before any other call"
description: "Before any IDMC work, derive the org in three calls and re-derive it every session instead of caching it: the v3 login (`userInfo.orgId`, `userInfo.orgName`, `userInfo.sessionId`, `products[].baseApiUrl`), `GET /api/v2/…"
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-046"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Establish org, pod and domain from the login before any other call

Before any IDMC work, derive the org in three calls and re-derive it every session instead of caching it: the v3 login (`userInfo.orgId`, `userInfo.orgName`, `userInfo.sessionId`, `products[].baseApiUrl`), `GET /api/v2/org` (the v2 id, `orgUUID`, parent and sub-orgs) and `GET /api/v2/agent` (an empty `[]` leaves entitlement unresolved, not absent). Record the org name, both id shapes, pod, domain label and base URL; guessing the pod was recorded as the most common way to lose an hour.

# Evidence

Live logins on two orgs (2026-07-25/26); the first milestone of an org migration (2026-09-28)[^evidence]

[^evidence]: Field evidence
