---
type: "IDMC Lesson"
title: "Assign agents to a runtime environment by POSTing the full agents list to /api/v2/runtimeEnvironment/<id>; move an agent by removing it first"
description: "`POST /saas/api/v2/runtimeEnvironment/<reId>` (`icSessionId`) with `{\"@type\":\"runtimeEnvironment\",\"name\":\"<name>\",\"isShared\":<bool>,\"agents\":[{\"@type\":\"agent\",\"id\":\"<agentId>\",\"orgId\":\"<orgId>\"}]}` sets the group's whol…"
tags: ["agent", "recipe"]
x-idmc-id: "L-AGENT-134"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Assign agents to a runtime environment by POSTing the full agents list to /api/v2/runtimeEnvironment/<id>; move an agent by removing it first

`POST /saas/api/v2/runtimeEnvironment/<reId>` (`icSessionId`) with `{"@type":"runtimeEnvironment","name":"<name>","isShared":<bool>,"agents":[{"@type":"agent","id":"<agentId>","orgId":"<orgId>"}]}` sets the group's whole agent list, so send the existing agents plus the new one. The vendor text quoted in the Terraform spec says that to move an agent you send one request that removes it from its current group, then one that adds it to the new group. `GET /api/v2/agent?includeUnassignedOnly=true` lists agents in no group. An idempotent provider treats name and isShared as ForceNew and reconciles only `agents`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
