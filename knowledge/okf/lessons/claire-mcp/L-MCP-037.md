---
type: "IDMC Lesson"
title: "The CLAIRE working action takes no arguments"
description: "The live schema of working is properties={}: it is cursor-based server-side polling and must be called without conversation_id."
tags: ["claire-mcp", "overturned"]
x-idmc-id: "L-MCP-037"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CLAIRE working action takes no arguments

The live schema of working is properties={}: it is cursor-based server-side polling and must be called without conversation_id. This corrects a published skill signature and an earlier catalog row that passed it.

# Evidence

Inspection of the working schema (properties={})[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MCP-074](../claire-mcp/L-MCP-074.md)
