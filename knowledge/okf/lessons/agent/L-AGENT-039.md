---
type: "IDMC Lesson"
title: "Select runtime-environment services and connectors headless with GET/PUT selections/ui"
description: "`GET https://<pod>.<domain>.informaticacloud.com/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` with header `IDS-SESSION-ID: <v2 icSessionId>` returns `{services:{selections:[...]}, connectors:{selections:[...]…"
tags: ["agent", "overturned"]
x-idmc-id: "L-AGENT-039"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Select runtime-environment services and connectors headless with GET/PUT selections/ui

`GET https://<pod>.<domain>.informaticacloud.com/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` with header `IDS-SESSION-ID: <v2 icSessionId>` returns `{services:{selections:[...]}, connectors:{selections:[...]}, additionalServices:{selections:[...]}}`, each selection `{id, name, internalName, mandatory, enabled, visible, productDependencies[], connectorDependencies[]}`. Save that body as the undo, edit only the `enabled` flags, and PUT the same body back to the same URL (200). Read it back, then poll `GET /api/v2/agent/details/<agentId>` until the engines are RUNNING. With `INFA-SESSION-ID` instead the route answers the login HTML page. The Administrator 'Enable or Disable Services' dialog calls this same PUT, and the managed MCP tool `secureagentmanagement.update_runtime_environment_selections` does the same job. This is the first proven PUT in IDMC.

# Evidence

PUT 200 plus read-back; engines RUNNING 18 min later; used for several on/off cycles (2026-09-28/29); UI walk showed the dialog calls it (2026-09-24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-079](../agent/L-AGENT-079.md)
* [L-AGENT-080](../agent/L-AGENT-080.md)
* [L-AGENT-081](../agent/L-AGENT-081.md)
