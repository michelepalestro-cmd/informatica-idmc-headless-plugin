---
type: "IDMC Lesson"
title: "Managed MCP servers speak protocol 2025-06-18 over streamable HTTP and bill as their backing services"
description: "Informatica-managed MCP servers use MCP protocol version 2025-06-18 over streamable HTTP (not stdio); your AI app is the host and each agent a client, with one connection per server; Informatica calls tools 'actions'."
tags: ["claire-mcp", "law"]
x-idmc-id: "L-MCP-008"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Managed MCP servers speak protocol 2025-06-18 over streamable HTTP and bill as their backing services

Informatica-managed MCP servers use MCP protocol version 2025-06-18 over streamable HTTP (not stdio); your AI app is the host and each agent a client, with one connection per server; Informatica calls tools 'actions'. Calls are billed as the underlying service API's IPUs. OAuth uses client credentials with a 5-minute default token lifetime (5 to 1440 minutes).

# Evidence

Vendor guide (April 2026)[^evidence]

[^evidence]: Field evidence
