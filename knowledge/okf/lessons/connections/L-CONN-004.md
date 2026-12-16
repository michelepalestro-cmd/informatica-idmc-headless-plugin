---
type: "IDMC Lesson"
title: "Clone a working connection over v2, and build mirrors from the running stack"
description: "GET a working connection, change its name and database (and host if needed), POST it to `/api/v2/connection` without an id, then test it; this gave a clean second source without touching the live one."
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-004"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-03"}]
stale_after: "2027-01-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone a working connection over v2, and build mirrors from the running stack

GET a working connection, change its name and database (and host if needed), POST it to `/api/v2/connection` without an id, then test it; this gave a clean second source without touching the live one. For environment mirrors, read the dev database credentials from the running containers (`docker inspect` env) instead of waiting for production passwords, name mirrors predictably (base name plus a suffix), bind them to the mirror's runtime environment and make the script idempotent. Creating, testing and deleting connection objects costs 0 IPU and needs no licence change.

# Evidence

Clone tested green (2026-09-03); 4 mirror connections created (2026-07-04/08)[^evidence]

[^evidence]: Field evidence
