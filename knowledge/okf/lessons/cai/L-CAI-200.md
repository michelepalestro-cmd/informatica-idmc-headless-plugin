---
type: "IDMC Lesson"
title: "The built-in ICS-API connector (ICS_API): Login outputs, session inputs and its action list"
description: "A connection of type ICS_API (attributes IcsLoginUrl, Username, Password) exposes the v2 platform as process actions: `Login` returns `ICS Server URL` and `ICS Session ID`, and every other action takes them as inputs `i…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-200"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The built-in ICS-API connector (ICS_API): Login outputs, session inputs and its action list

A connection of type ICS_API (attributes IcsLoginUrl, Username, Password) exposes the v2 platform as process actions: `Login` returns `ICS Server URL` and `ICS Session ID`, and every other action takes them as inputs `icsSessionUrl` and `icSessionId`. Actions used in practice: List Agents, List Mappings, Get Mapping, List Tasks, List Mapping Configuration Task, List Task Flows, Create Mapping Task (input `MappingTask` = `<name>`, `<agentId>`, `<mappingId>` plus parameters), Get Audit Log (`batchId`, `batchSize`) and Logout. Use it for quick v2 reads without writing a service connector; log out at the end. Refines [L-CONN-148](../connections/L-CONN-148.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
