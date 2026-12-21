---
type: "IDMC Lesson"
title: "Check a Connection in a target org by name over v2, not with v3 lookup; missing answers 404 or 403 APP_13436"
description: "The v3 lookup does not reliably resolve CDI Connection objects (`SYS/<name>`, type Connection) by path+type and can report existing connections missing or unknown."
tags: ["migration", "gotcha", "403", "404", "APP_13436", "HTTP 403"]
x-idmc-id: "L-MIG-103"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Check a Connection in a target org by name over v2, not with v3 lookup; missing answers 404 or 403 APP_13436

The v3 lookup does not reliably resolve CDI Connection objects (`SYS/<name>`, type Connection) by path+type and can report existing connections missing or unknown. Validate them with `GET /api/v2/connection/name/<url-encoded name>` (last path segment); a connection that does not exist answers 404 or HTTP 403 `APP_13436` with a 'no object named connection' message, which must be classified as missing rather than as a permissions error. Connection and AgentGroup objects live under the `SYS/` root in packages and locations; everything else under `Explore/`.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
