---
type: "IDMC Lesson"
title: "cdgcdataprofiling list_profiles and create_profile are advertised but answer 'Unknown tool'"
description: "`tools/list` on the `cdgcdataprofiling` server lists `list_profiles` (required `dataAssetId`) and `create_profile`, and schema validation runs (a missing argument gives -32602), but a valid call returns 'The tool's back…"
tags: ["claire-mcp", "gotcha", "400"]
x-idmc-id: "L-MCP-164"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-16"}]
stale_after: "2027-04-15"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# cdgcdataprofiling list_profiles and create_profile are advertised but answer 'Unknown tool'

`tools/list` on the `cdgcdataprofiling` server lists `list_profiles` (required `dataAssetId`) and `create_profile`, and schema validation runs (a missing argument gives -32602), but a valid call returns 'The tool's backend request failed: 400 Bad Request: {"error":"Unknown tool: list_profiles ...}'. This is the same pattern as [L-MCP-153](../claire-mcp/L-MCP-153.md). Profile over the Data Profiling REST service, or for a quick 'before' picture run read-only aggregate counts in the source. Re-test the tool on each org before you tell a customer it is missing.

# Evidence

2026-12-15 and 2026-12-16 on one org, with a valid dataAssetId from the catalog[^evidence]

[^evidence]: Field evidence
