---
type: "IDMC Lesson"
title: "Cache the long-lived identity session and the 30-minute JWT separately; each server keeps its own session"
description: "A colleague's MCP fleet reports the identity-service session lasting about 8 hours and the JWT 30 minutes, with a JWT refresh from the cached identity session taking about 0.5 s and no credential prompt."
tags: ["auth", "recipe", "401"]
x-idmc-id: "L-AUTH-029"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Cache the long-lived identity session and the 30-minute JWT separately; each server keeps its own session

A colleague's MCP fleet reports the identity-service session lasting about 8 hours and the JWT 30 minutes, with a JWT refresh from the cached identity session taking about 0.5 s and no credential prompt. Cache both on disk with the org id and base URL (for example one file per server and role): cold start about 6 to 8 s, warm start about 0 s. Each MCP or product server holds its own session, so a 401 from one server only means that server needs its own login. Not probed here.

# Evidence

Colleague architecture document v1.0 (2026-07-16); shim behaviour (2026-07-26)[^evidence]

[^evidence]: Field evidence
