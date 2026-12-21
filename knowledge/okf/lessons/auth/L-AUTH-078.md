---
type: "IDMC Lesson"
title: "Never send a v3 session to a v2 endpoint; always keep two separate sessions"
description: "July notes held that a v3 sessionId sent to a v2 endpoint returns a misleading 200 HTML page or a 404, so two logins and two caches are mandatory."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-078"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
status: "deprecated"
superseded_by: "/lessons/auth/L-AUTH-020.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never send a v3 session to a v2 endpoint; always keep two separate sessions

July notes held that a v3 sessionId sent to a v2 endpoint returns a misleading 200 HTML page or a 404, so two logins and two caches are mandatory. September wrappers ran v2 and v3 on one session value; the July case probably involved a JWT-form sessionId. Was believed 2026-07-05 to 2026-09-20; overturned by [L-AUTH-020](../auth/L-AUTH-020.md).

# Evidence

July field notes (2026-07-05 to 07-08)[^evidence]

[^evidence]: Field evidence
