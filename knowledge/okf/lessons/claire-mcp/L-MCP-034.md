---
type: "IDMC Lesson"
title: "CLAIRE agent MCP: the four-step call sequence"
description: "(1) new_conversation (no arguments) as the very first action of every chat session, before any skill call, and not again mid-conversation unless deliberately resetting."
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-034"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE agent MCP: the four-step call sequence

(1) new_conversation (no arguments) as the very first action of every chat session, before any skill call, and not again mid-conversation unless deliberately resetting. (2) OrchestratorSkill, or MdmOrchestratorSkill for mastered entities, golden records, hierarchies and match/merge, with one natural-language prompt (the only required argument); it returns immediately because it is a submission. (3) working with no arguments, polled at about 1-second intervals; it is cursor-based and returns only what queued since the last call, so never skip calls. (4) Stop on a sentinel.

# Evidence

Live tool schemas read from a connected CLAIRE MCP server[^evidence]

[^evidence]: Field evidence
