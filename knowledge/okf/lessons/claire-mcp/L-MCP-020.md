---
type: "IDMC Lesson"
title: "MCP OAuth token lifetime is set in minutes: raise it for daemons"
description: "The access-token timeout defaults to 5 minutes in the UI, with a range of 5 to 1440 minutes; accessTimeout 1440 in the create body gave tokens with expires_in 86,400 s (24 h)."
tags: ["claire-mcp", "gotcha", "400"]
x-idmc-id: "L-MCP-020"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MCP OAuth token lifetime is set in minutes: raise it for daemons

The access-token timeout defaults to 5 minutes in the UI, with a range of 5 to 1440 minutes; accessTimeout 1440 in the create body gave tokens with expires_in 86,400 s (24 h). Five minutes is too short for a background job or a gateway, so raise it deliberately, and scope each client to the servers its consumer needs. (One note recorded accessTimeout in seconds; the unit is minutes.)

# Evidence

A gateway logged 'token refreshed' with 86,400 s; vendor guide pp.17-18[^evidence]

[^evidence]: Field evidence
