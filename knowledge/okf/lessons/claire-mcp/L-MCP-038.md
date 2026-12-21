---
type: "IDMC Lesson"
title: "working is a temporary polling shim: isolate polling, and expect loop bugs"
description: "The server documents working as a local polling shim that will be removed once native progress streaming ships, so put polling behind one function and the swap becomes a single edit."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# working is a temporary polling shim: isolate polling, and expect loop bugs

The server documents working as a local polling shim that will be removed once native progress streaming ships, so put polling behind one function and the swap becomes a single edit. Most integration bugs are loop bugs, not auth bugs: a self-generated conversation id, dropping it on the second call, passing arguments to working, surfacing 'Still working...', or stopping before a sentinel.

# Evidence

Server self-description in the live tool schema[^evidence]

[^evidence]: Field evidence
