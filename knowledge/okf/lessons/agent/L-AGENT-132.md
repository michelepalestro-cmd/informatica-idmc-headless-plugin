---
type: "IDMC Lesson"
title: "Runtime-environment (agent group) configuration properties are REST-editable: GET/PUT/DELETE /api/v2/runtimeEnvironment/<id>/configs[/details][/linux64|/win64]"
description: "With `icSessionId`: `GET /saas/api/v2/runtimeEnvironment/<reId>/configs` returns only the properties overridden at group level, and `/configs/details` returns all of them, keyed by service and then property type."
tags: ["agent", "route", "403", "REPO_54014"]
x-idmc-id: "L-AGENT-132"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Runtime-environment (agent group) configuration properties are REST-editable: GET/PUT/DELETE /api/v2/runtimeEnvironment/<id>/configs[/details][/linux64|/win64]

With `icSessionId`: `GET /saas/api/v2/runtimeEnvironment/<reId>/configs` returns only the properties overridden at group level, and `/configs/details` returns all of them, keyed by service and then property type. `PUT .../configs` with `{"<serviceName>":[{"<type>":[{"name":"<prop>","value":"<v>","isCustom":"true"|"false","isSensitive":"true"|"false"}]}]}` sets one. `DELETE .../configs` resets every override. Append `/linux64` or `/win64` to target one platform. This is the group-level counterpart of the System/Custom Configuration that the KB says has no REST verb and edits through the legacy agent.do form. Try it on a scratch group, read back, and check that the agents' engines restart. A second client adds: an agent id instead of the group id answers 403 REPO_54014, and group settings replace agent settings. Per-agent configuration still has no REST verb ([L-AGENT-088](../agent/L-AGENT-088.md)); this covers the group level only. Refines [L-AGENT-088](../agent/L-AGENT-088.md) (which holds for per-agent configuration); probe the group route before relying on it.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
