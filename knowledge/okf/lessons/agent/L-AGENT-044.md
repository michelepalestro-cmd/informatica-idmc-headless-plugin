---
type: "IDMC Lesson"
title: "These agent routes do not enable services"
description: "Still valid as negative facts: `POST /api/v2/agent/service` answers router artifacts (403 APP_13401 or 500 CMN_001); `/api/v2/agent/selectiveservices` gives 500; `POST /api/v2/agent/<agentId>` with `agentEngines[].desir…"
tags: ["agent", "gotcha", "403", "500", "APP_13401", "CMN_001"]
x-idmc-id: "L-AGENT-044"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# These agent routes do not enable services

Still valid as negative facts: `POST /api/v2/agent/service` answers router artifacts (403 APP_13401 or 500 CMN_001); `/api/v2/agent/selectiveservices` gives 500; `POST /api/v2/agent/<agentId>` with `agentEngines[].desiredStatus=RUNNING` returns 500 or an identity-service redirect and reads back `agentEngines: []` (a silent no-op, also as a parent-org admin); `/public/core/v3/runtimeEnvironments` does not select anything. Use the selections route ([L-AGENT-039](../agent/L-AGENT-039.md)).

# Evidence

Probed 2026-07-04 and 2026-07-26[^evidence]

[^evidence]: Field evidence
