---
type: "IDMC Lesson"
title: "Enable the Process Server service headless through the runtime-environment selections PUT"
description: "In July every REST attempt to enable an agent service failed: `POST /api/v2/agent/service` gave 403 `APP_13401` or 500 `CMN_001` (router artifacts that bogus twins return too), `/api/v2/agent/selectiveservices` 500, `PO…"
tags: ["cai", "overturned", "403", "500", "APP_13401", "CMN_001"]
x-idmc-id: "L-CAI-066"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Enable the Process Server service headless through the runtime-environment selections PUT

In July every REST attempt to enable an agent service failed: `POST /api/v2/agent/service` gave 403 `APP_13401` or 500 `CMN_001` (router artifacts that bogus twins return too), `/api/v2/agent/selectiveservices` 500, `POST /api/v2/agent` with `agentEngines[].desiredStatus` was a silent no-op, `/public/core/v3/runtimeEnvironments` 404; the Administrator toggle (Runtime Environments > agent > Application Integration) was the only path. By September `GET https://<pod>.<domain>.informaticacloud.com/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` and a `PUT` of the edited body, both with `IDS-SESSION-ID: <v2 icSessionId>`, changed service and connector selections headless (read back after the PUT; `INFA-SESSION-ID` returns the login HTML). Application Integration (the Process Server) is one of the service flags in that body. After enablement the agent downloads `package-process-engine` in about 2-3 minutes. Supersedes [L-CAI-109](../cai/L-CAI-109.md).

# Evidence

July probes 403/500/no-op (2026-07-09); selections PUT 200 with read-back and engines RUNNING (2026-09-28); the Application Integration flag read enabled:true in the same body (2026-09-23)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CAI-109](../cai/L-CAI-109.md)
