---
type: "IDMC Lesson"
title: "A custom MCP fleet changes ergonomics, not capability"
description: "Wrapping the REST surface in your own MCP servers buys discoverability, session handling, role selection and parallelism, but no capability the API lacks."
tags: ["claire-mcp", "decision"]
x-idmc-id: "L-MCP-045"
x-idmc-kind: "DECISION"
generated: {"by": "idmc-mp/kb", "at": "2026-07-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A custom MCP fleet changes ergonomics, not capability

Wrapping the REST surface in your own MCP servers buys discoverability, session handling, role selection and parallelism, but no capability the API lacks. Split servers by product to keep each tool list small (a specialist sees 15-46 tools instead of about 110) and to isolate a broken plane; the trade-off is that every server logs in independently. Treat any fleet's tool inventory as its author's code, not as a product spec.

# Evidence

A reference fleet document; not probed[^evidence]

[^evidence]: Field evidence
