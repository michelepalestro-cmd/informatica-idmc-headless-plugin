---
type: "IDMC Lesson"
title: "Each MCP server holds its own session; IDS_085 with 400 means a valid credential on the wrong pod"
description: "A 401 on one MCP server says nothing about the others, because each server (and each server in a custom fleet) logs in independently."
tags: ["claire-mcp", "gotcha", "400", "401", "HTTP 400", "IDS_085"]
x-idmc-id: "L-MCP-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Each MCP server holds its own session; IDS_085 with 400 means a valid credential on the wrong pod

A 401 on one MCP server says nothing about the others, because each server (and each server in a custom fleet) logs in independently. IDS_085 'User name or password is not valid' with HTTP 400 usually means the right credential sent to the wrong domain or pod, not a bad password: check the host before resetting anything.

# Evidence

Independent 401s per server; IDS_085 resolved by using the correct login host[^evidence]

[^evidence]: Field evidence
