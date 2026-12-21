---
type: "IDMC Lesson"
title: "Using MCP may require switching the org's REST authentication to JWT (vendor statement, unverified)"
description: "Informatica staff stated that MCP needs the org's REST authentication type switched from Session ID to JWT (Administrator > Settings > General settings > Authentication type), which breaks every client that authenticate…"
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-027"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-02"}
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Using MCP may require switching the org's REST authentication to JWT (vendor statement, unverified)

Informatica staff stated that MCP needs the org's REST authentication type switched from Session ID to JWT (Administrator > Settings > General settings > Authentication type), which breaks every client that authenticates with INFA-SESSION-ID or icSessionId until it moves to Bearer JWT. The vendor guide says session ID or JWT works depending on the org's configuration, and later calls succeeded with Bearer JWT plus IDS-SESSION-ID and with OAuth tokens; whether that org's toggle had been flipped is not recorded. Check the setting before changing it, and never flip it under a live workload.

# Evidence

Vendor statement and an enablement plan; untested[^evidence]

[^evidence]: Field evidence
