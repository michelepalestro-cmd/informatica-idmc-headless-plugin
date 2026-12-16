---
type: "IDMC Lesson"
title: "v2 lookups by name: runtimeEnvironment/name/<n>, agent/name/<n>, org/name/<n>; agent/details?onlyStatus=true; server/serverTime"
description: "With `icSessionId`: `GET /api/v2/runtimeEnvironment/name/<name>`, `GET /api/v2/agent/name/<name>` and `GET /api/v2/org/name/<subOrgName>` resolve objects by name without listing everything."
tags: ["agent", "route"]
x-idmc-id: "L-AGENT-135"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 lookups by name: runtimeEnvironment/name/<n>, agent/name/<n>, org/name/<n>; agent/details?onlyStatus=true; server/serverTime

With `icSessionId`: `GET /api/v2/runtimeEnvironment/name/<name>`, `GET /api/v2/agent/name/<name>` and `GET /api/v2/org/name/<subOrgName>` resolve objects by name without listing everything. `GET /api/v2/agent/details/<agentId>?onlyStatus=true` returns a lighter status-only payload that suits polling. `GET /api/v2/server/serverTime` returns the pod clock, which helps when you build schedule start times or activity-log windows.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
