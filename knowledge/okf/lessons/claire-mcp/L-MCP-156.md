---
type: "IDMC Lesson"
title: "Managed list tools ignore page limits, and several argument rules are not in the schema"
description: "list_connections, ts_get_connections and idmc_connection_list return every connection (84 KB for 68 connections), idmc_taskflow_list_linear 198 KB in 7 s, idmc_task_list_by_type 480 KB: none takes a limit, so prefer the…"
tags: ["claire-mcp", "gotcha", "403", "404", "480", "APP_13436", "VCS_004"]
x-idmc-id: "L-MCP-156"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Managed list tools ignore page limits, and several argument rules are not in the schema

list_connections, ts_get_connections and idmc_connection_list return every connection (84 KB for 68 connections), idmc_taskflow_list_linear 198 KB in 7 s, idmc_task_list_by_type 480 KB: none takes a limit, so prefer the by-name or by-id tools. Hidden rules met: auditmanagement.search_security_log rejects a limit below 100 (V3API_IDSError_003 'must be between 100 and 1000') and wants an entryTime range; idmc_ingestion_file_activity needs taskId or runId although nothing is marked required; idmc_runtime_get_by_name takes the runtime environment name, not the agent name (404 APP_13436); idmc_source_control_commit_history fails VCS_004 when the org has no Git connection; dataqualityassets.get_asset answers 403 ERR_FORBIDDEN on vendor-supplied cleanse assets and works on the org's own dictionaries; ipumanagement exports are async (jobId, status CREATED, still CREATED after 20 s).

# Evidence

Proven 2026-11-20: payload sizes and error codes recorded per call in one org[^evidence]

[^evidence]: Field evidence
