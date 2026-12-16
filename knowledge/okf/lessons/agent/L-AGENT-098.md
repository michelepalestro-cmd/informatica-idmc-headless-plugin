---
type: "IDMC Lesson"
title: "'Received new AppSpec' is inventory, not enablement: a deploy starts only when a service is selected"
description: "At registration the agent logs `AGENT_10014 AgentCore received new AppSpec [<service>, <version>]` for every service the org is entitled to, including ones never selected."
tags: ["agent", "gotcha", "AGENT_10014", "LCM_10001", "SERVICE_10000"]
x-idmc-id: "L-AGENT-098"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Received new AppSpec' is inventory, not enablement: a deploy starts only when a service is selected

At registration the agent logs `AGENT_10014 AgentCore received new AppSpec [<service>, <version>]` for every service the org is entitled to, including ones never selected. Only a selection change produces `LCM_10001 Deploying app <service>-<version>`, `SERVICE_10000 ... state has changed to [DEPLOYING]` and a new folder under `<agent_home>/apps/`. To find when and what was switched on, read those lines and the `apps/` folder timestamps, not the AppSpec lines. Selecting another org's whole service list on a small shared host deployed about nine extra services within minutes (a Process Server failing its status script beside another agent's ports, load 18 on 4 vCPU): see [L-AGENT-041](../agent/L-AGENT-041.md).

# Evidence

AppSpec lines for every entitled service at registration vs LCM_10001 / DEPLOYING lines and new apps/ folders at the moment a selection changed (2026-09-28 and 2026-09-30)[^evidence]

[^evidence]: Field evidence
