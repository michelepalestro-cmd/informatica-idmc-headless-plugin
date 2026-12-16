---
type: "IDMC Lesson"
title: "A CLAIRE orchestrator MCP that lists zero tools may be a mis-pointed local config"
description: "The CLAIRE agent MCP endpoint (claire-orchestrator-ai-agent) listed 0 tools, or only new_conversation and working, for an org, and the local MCP config turned out to point at a different org than the one under test."
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-033"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CLAIRE orchestrator MCP that lists zero tools may be a mis-pointed local config

The CLAIRE agent MCP endpoint (claire-orchestrator-ai-agent) listed 0 tools, or only new_conversation and working, for an org, and the local MCP config turned out to point at a different org than the one under test. Check which identity URL, user and org a local MCP server logs into before drawing conclusions, enumerate the org's managed registry (its datamanagementorchestrator exposes orchestrate), and test CLAIRE GPT through a scripted web UI session when the MCP route stays empty.

# Evidence

0 tools listed; config inspection; orchestrate listed live in the managed registry[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-073](../claire-mcp/L-MCP-073.md)
