---
type: "IDMC Lesson"
title: "A subagent that writes one very large file in a single response can die mid-write: split big scripts into modules"
description: "Workflow or subagent lanes that try to write one very large file (a long script or document) in a single response can fail with 'API Error: The response stopped arriving', and that output is lost."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-127"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A subagent that writes one very large file in a single response can die mid-write: split big scripts into modules

Workflow or subagent lanes that try to write one very large file (a long script or document) in a single response can fail with 'API Error: The response stopped arriving', and that output is lost. Ask agents for modules or sections of moderate size, each written in its own call, with a small entry point that imports them, and check that each file exists and compiles before the next one is written. Newer evidence: [L-METHOD-152](../claude-method/L-METHOD-152.md).

# Evidence

Workflow agents building a plan and its tool set died with 'API Error: The response stopped arriving' while writing one large file; the tools were then built as several modules (2026-10-04)[^evidence]

[^evidence]: Field evidence
