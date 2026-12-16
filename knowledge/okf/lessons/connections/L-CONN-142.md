---
type: "IDMC Lesson"
title: "Partial connection update: POST /api/v2/connection/<id> with header Update-Mode: PARTIAL"
description: "`POST <serverUrl>/api/v2/connection/<connId>` normally replaces every attribute, which is why secrets must be re-supplied."
tags: ["connections", "route"]
x-idmc-id: "L-CONN-142"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Partial connection update: POST /api/v2/connection/<id> with header Update-Mode: PARTIAL

`POST <serverUrl>/api/v2/connection/<connId>` normally replaces every attribute, which is why secrets must be re-supplied. Sending header `Update-Mode: PARTIAL` changes only the attributes present in the body (still include `"@type":"connection"`); verified live in a partial-update smoke test. Use it to change one parameter without re-sending passwords. `GET /api/v2/connection` ignores `type` and `name` query parameters, so filter client-side.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
