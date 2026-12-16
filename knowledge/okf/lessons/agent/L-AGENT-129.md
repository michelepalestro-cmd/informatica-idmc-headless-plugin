---
type: "IDMC Lesson"
title: "Rename a Secure Agent headless through the agent.do form's name field"
description: "There is no REST rename for an agent (the v2 agent resource documents GET and DELETE only)."
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-129"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Rename a Secure Agent headless through the agent.do form's name field

There is no REST rename for an agent (the v2 agent resource documents GET and DELETE only). Read `GET /runtime/app/agent.do?actionMethod=displayUpdate&id=<agentId>`, change the form's `name` text field (maxlength 100, must be unique in the org case-insensitively; spaces allowed) and POST the whole form back with `actionMethod=update` (session cookie + double-submit CSRF, packed `configFormJson`). Verify with `GET /api/v2/agent/name/<url-encoded name>`. Verified live: overrides were unchanged and no service restarted.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
