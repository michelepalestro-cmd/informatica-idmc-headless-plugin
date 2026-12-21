---
type: "IDMC Lesson"
title: "Read each server's endpoint from the registry instead of building it"
description: "Two managed-server host patterns were recorded: `https://a2e-prod-<pod>-mcp.<domain>.informaticacloud.com/mcp-servers/public/`..."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-029"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read each server's endpoint from the registry instead of building it

Two managed-server host patterns were recorded: `https://a2e-prod-<pod>-mcp.<domain>.informaticacloud.com/mcp-servers/public/`... in July-era examples, and `https://mcp.<domain>.informaticacloud.com/mcp-servers/public/<context>` as serverEndpointUrl in the September registry. Take serverEndpointUrl from the registry (or from the server's Configuration tab code block) rather than constructing it.

# Evidence

Registry reads (2026-09-28); vendor and July examples[^evidence]

[^evidence]: Field evidence
