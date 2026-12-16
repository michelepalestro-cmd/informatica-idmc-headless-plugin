---
type: "IDMC Lesson"
title: "Managed tool failures arrive as HTTP 200 with a text body, and some 'successes' are stack traces"
description: "A failing tool still answers HTTP 200 and a JSON-RPC result; the failure is only in the result text: 'The tool's backend request failed: '<status> <reason>: <backend body>''."
tags: ["claire-mcp", "gotcha", "500", "HTTP 200"]
x-idmc-id: "L-MCP-154"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-20"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-20"}]
stale_after: "2027-03-20"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Managed tool failures arrive as HTTP 200 with a text body, and some 'successes' are stack traces

A failing tool still answers HTTP 200 and a JSON-RPC result; the failure is only in the result text: 'The tool's backend request failed: '<status> <reason>: <backend body>''. JSON-RPC errors (-32602) appear only for schema validation, and isError was never set. Two successes were not: caijobmanagement.get_process_full_log returned a Java UnsupportedOperationException ('Hephaestus storage integration not implemented yet') as its normal payload, and get_process_state on a running process returned 500 AeClusterProcessLockException. get_connector_schema and get_process_coordinator answer 'Operation completed successfully' with no data. Check the text for 'request failed' and for stack-trace markers, never the HTTP status.

# Evidence

Proven 2026-11-20: 22 failing calls across 12 servers, all HTTP 200[^evidence]

[^evidence]: Field evidence
