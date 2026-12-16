---
type: "IDMC Lesson"
title: "Do not front a write-capable IDMC MCP with an unattended claude -p --dangerously-skip-permissions bot"
description: "A Slack Socket Mode bot passed every channel message to `claude -p <msg> --mcp-config <cfg> --dangerously-skip-permissions`."
tags: ["claude-method", "security"]
x-idmc-id: "L-METHOD-164"
x-idmc-kind: "SECURITY"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not front a write-capable IDMC MCP with an unattended claude -p --dangerously-skip-permissions bot

A Slack Socket Mode bot passed every channel message to `claude -p <msg> --mcp-config <cfg> --dangerously-skip-permissions`. The MCP config exposes create, update and delete for CDGC assets, catalog sources and marketplace objects. Any channel member, or text injected into a catalog description the model reads, can then trigger writes with no approval. If a chat front end is needed, give it a read-only tool set or keep a confirm gate that a human answers.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes); not probed here[^evidence]

[^evidence]: Field evidence
