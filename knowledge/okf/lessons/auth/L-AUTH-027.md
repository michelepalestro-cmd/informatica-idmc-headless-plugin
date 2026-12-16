---
type: "IDMC Lesson"
title: "The v2 session dies 30 minutes after grant regardless of activity"
description: "Treat the v2 `icSessionId`, and JWTs derived from a session, as absolute 30-minute credentials: store the grant time with the session and log in again when it is older than 24 to 25 minutes (1,500 s), before a long batc…"
tags: ["auth", "overturned", "401", "500"]
x-idmc-id: "L-AUTH-027"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The v2 session dies 30 minutes after grant regardless of activity

Treat the v2 `icSessionId`, and JWTs derived from a session, as absolute 30-minute credentials: store the grant time with the session and log in again when it is older than 24 to 25 minutes (1,500 s), before a long batch starts; on an API 401 drop the cache and log in exactly once more. The 30-minute idle figure is documented for MDM SaaS sessions, a different plane.

# Evidence

Sessions died at 30 minutes during a long migration although calls kept flowing (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AUTH-080](../auth/L-AUTH-080.md)
