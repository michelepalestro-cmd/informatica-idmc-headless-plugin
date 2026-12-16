---
type: "IDMC Lesson"
title: "The November 2026 registry: 25 managed servers and 271 tools, including four CAI servers"
description: "Two orgs on two pods each listed the same 25 managed servers with 271 tools, 156 of them marked readOnlyHint."
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-151"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The November 2026 registry: 25 managed servers and 271 tools, including four CAI servers

Two orgs on two pods each listed the same 25 managed servers with 271 tools, 156 of them marked readOnlyHint. New since the September count: caiadministration (14 tools: schedules, URN mappings, email config), cai-asset-management (16: list, search, publish, unpublish and update CAI assets, deployment logs), caiconnectionmgmt (3: event connections), caijobmanagement (30: process instances, logs, alarms, run, suspend, resume, terminate) and dataqualityassets (12: cleanse and dictionary assets). The four October servers (policymanagement 32, ordermanagement 8, idmcassetdocumentation 35, cdgccatalogassethistory 1) are live, not documented-only. secureagentmanagement, usermanagement and logmanagement were absent from both registries, so never assume a server from another org's list. Refines [L-MCP-132](../claire-mcp/L-MCP-132.md).

# Evidence

Proven 2026-11-20: registry read with expandTools and tools/list on all 25 servers in two orgs[^evidence]

[^evidence]: Field evidence
