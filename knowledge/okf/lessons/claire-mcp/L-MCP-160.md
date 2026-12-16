---
type: "IDMC Lesson"
title: "CAI is now on MCP: read tools work, publish and run are listed"
description: "cai-asset-management answered list_assets, search_deployed_processes, search_deployed_services, search_deployment_logs, search_contributions, deployment_audit, get_asset_path and list_assets_in_location; caijobmanagemen…"
tags: ["claire-mcp", "fact"]
x-idmc-id: "L-MCP-160"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI is now on MCP: read tools work, publish and run are listed

cai-asset-management answered list_assets, search_deployed_processes, search_deployed_services, search_deployment_logs, search_contributions, deployment_audit, get_asset_path and list_assets_in_location; caijobmanagement answered list_processes, count_processes, get_process_detail and list_alarms; caiadministration answered list_schedules (tenantContextId = the org's v3 id) and get_email_config. The same servers list publish_assets, unpublish_assets, update_assets, run_process, suspend, resume, retry and terminate: the 'no MCP verb publishes a CAI process' wall ([L-MCP-003](../claire-mcp/L-MCP-003.md)) may be closing, but no CAI write was called. Prove one on a throwaway process before relying on it.

# Evidence

Proven 2026-11-20 for the reads (two orgs); the writes observed in tools/list only, not called[^evidence]

[^evidence]: Field evidence
