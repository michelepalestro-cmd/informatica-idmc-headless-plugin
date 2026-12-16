---
type: "IDMC Lesson"
title: "The managed MCP catalog: 20 servers, and the documented argument schemas of the agent tools"
description: "The September 2026 guide documents 20 shared servers (protocol 2025-06-18, streamable HTTP), and one org's registry listed 20, including an order-management server with the full order lifecycle (create, get, list, appro…"
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-119"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The managed MCP catalog: 20 servers, and the documented argument schemas of the agent tools

The September 2026 guide documents 20 shared servers (protocol 2025-06-18, streamable HTTP), and one org's registry listed 20, including an order-management server with the full order lifecycle (create, get, list, approve, reject, cancel, fulfill, delete). Agent tool schemas: `data_explore` requires `prompt`, `name` and `external_id`, and takes `conversation_id` or `history`, `deferred`, `events`, `reasoning` and `artifacts`; `request_upload_url` returns a single-use PUT URL valid for 5 minutes; `data_profiling` profiles catalog assets only (files go through `data_quality_cleansing`); `get_skill_execution_updates` streams REASONING_TRACE, EXECUTION_INSIGHT, TOKEN, HUMAN_PROBE, PLAN and ARTIFACT frames (GridView, PropertiesView, GraphView, DataExploreResult). An OAuth 2.1 server for human-in-the-loop clients was rolled out in September 2026; OAuth 2.0 client credentials remain for machine-to-machine. Composite servers (the only kind a newer org can create, [L-MCP-081](../claire-mcp/L-MCP-081.md)) have documented prerequisites for the CAI process behind them: active and published as an API, deployed with Basic Authentication (anonymous access cannot be used), REST/SOAP binding, running on the Cloud Server (not a Secure Agent), and not restricted to accept requests only from the API Gateway; documented limits are 1,000 requests a minute and a 1 MB payload. Creating the server selects the process and the operations to expose as tools; deploying it creates an instance agents can call (one server can be deployed several times), and after the process changes you update the server and refresh each deployed instance. The IDMC Troubleshooting managed server is a preview since the July 2026 release (evaluation only), and the Audit Management server is read-only telemetry (audit trail plus security and identity events). Newer evidence: [L-MCP-131](../claire-mcp/L-MCP-131.md).

# Evidence

Vendor MCP getting-started guide (September 2026); one org's managed registry listed 20 servers (proven 2026-10-01); composite-server, troubleshooting-server and audit-server pages of the vendor MCP guide read 2026-09-29, composite creation not exercised[^evidence]

[^evidence]: Field evidence
