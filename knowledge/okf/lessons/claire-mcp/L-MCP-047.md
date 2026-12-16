---
type: "IDMC Lesson"
title: "Do not spawn a sub-agent for a simple single-domain query"
description: "A direct tool call answers a single-domain question in about 3-5 s, versus about 8 s through a sub-agent; parallel sub-agents only pay off on multi-domain fan-out (about 28 s versus 60 s sequential) or phased workflows."
tags: ["claire-mcp", "perf"]
x-idmc-id: "L-MCP-047"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Do not spawn a sub-agent for a simple single-domain query

A direct tool call answers a single-domain question in about 3-5 s, versus about 8 s through a sub-agent; parallel sub-agents only pay off on multi-domain fan-out (about 28 s versus 60 s sequential) or phased workflows. No methodology was given, and parallel agents also multiply IPU billing on the backing calls.

# Evidence

Reported, not measured here[^evidence]

[^evidence]: Field evidence
