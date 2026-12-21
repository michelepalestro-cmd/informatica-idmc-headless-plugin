---
type: "IDMC Lesson"
title: "v2 list routes ignore filter parameters: /api/v2/connection drops type and name, /api/v2/agent drops limit and skip"
description: "Live calls showed `GET /api/v2/connection` ignores `type` and `name` query parameters and returns every connection in the org, and `GET /api/v2/agent` ignores `limit` and `skip`."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-149"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 list routes ignore filter parameters: /api/v2/connection drops type and name, /api/v2/agent drops limit and skip

Live calls showed `GET /api/v2/connection` ignores `type` and `name` query parameters and returns every connection in the org, and `GET /api/v2/agent` ignores `limit` and `skip`. Filter client-side, or use the routes that do filter: `/api/v2/connection/name/<url-encoded name>`, `/api/v2/connection/search?uiType=<type>&runtimeEnvironmentId=<id>` ([L-CONN-143](../connections/L-CONN-143.md)) and `/api/v2/agent/name/<name>`. A filtered-looking call that returns the full list is not proof that every row matched. Refines [L-CDI-315](../cdi/L-CDI-315.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
