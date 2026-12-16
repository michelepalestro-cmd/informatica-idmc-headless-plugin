---
type: "IDMC Lesson"
title: "Many managed tools are the same backend under different servers"
description: "idmcassetdocumentation, troubleshooting, jobmanagement and diassetpromotion return byte-identical payloads for objects search (idmc_objects_search, ts_find_objects, search_tasks, search_task_asset, search_assets), conne…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-158"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Many managed tools are the same backend under different servers

idmcassetdocumentation, troubleshooting, jobmanagement and diassetpromotion return byte-identical payloads for objects search (idmc_objects_search, ts_find_objects, search_tasks, search_task_asset, search_assets), connection lists, agent lists, mapping details and the activity log; connectionmanagement.get_connection and idmc_connection_get also match. Count distinct backends, not tools, when sizing what MCP adds, and give an OAuth client one server per need: troubleshooting alone covers agents, connections, mappings, schedules, running jobs and session logs, read-only.

# Evidence

Proven 2026-11-20: identical byte counts and first records across four servers in one org[^evidence]

[^evidence]: Field evidence
