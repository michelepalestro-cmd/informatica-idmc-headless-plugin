---
type: "IDMC Lesson"
title: "Call an MCP server over streamable HTTP: initialize, initialized, then tools"
description: "POST the endpoint with JSON-RPC {`\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"initialize\",\"params\":{\"protocolVersion\":\"2025-06-18\",\"capabilities\":{},\"clientInfo\":{\"name\":\"<client>\",\"version\":\"1\"`}}} and Accept: application/json, t…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-028"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Call an MCP server over streamable HTTP: initialize, initialized, then tools

POST the endpoint with JSON-RPC {`"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"<client>","version":"1"`}}} and Accept: application/json, text/event-stream; keep the Mcp-Session-Id response header and send it on every later call; post {"jsonrpc":"2.0","method":"notifications/initialized"}, then tools/list and tools/call. Answers may be SSE: parse the 'data:' lines.

# Evidence

tools/list returned 89 tools through a gateway[^evidence]

[^evidence]: Field evidence
