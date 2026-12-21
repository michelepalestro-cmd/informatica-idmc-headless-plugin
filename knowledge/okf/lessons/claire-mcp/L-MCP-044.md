---
type: "IDMC Lesson"
title: "Managed agent servers use submit-then-poll with get_skill_execution_updates"
description: "The managed agent-style servers (dataqualityagent, with the same shape for the orchestrator and exploration agents) return context.conversation_id and context.message_id immediately."
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-044"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-27"}]
stale_after: "2027-01-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Managed agent servers use submit-then-poll with get_skill_execution_updates

The managed agent-style servers (dataqualityagent, with the same shape for the orchestrator and exploration agents) return context.conversation_id and context.message_id immediately. Poll get_skill_execution_updates {conversation_id, message_id, cursor, events, reasoning}, feeding back pagination.cursor and waiting pagination.poll_interval_ms (about 1.5 s), until pagination.has_more is false and the status is SUCCESS, PARTIAL_SUCCESS or FAILED. A HUMAN_PROBE item stops the loop: answer it with the same skill ({prompt 'yes', conversation_id, deferred true}) and poll the new context. Item types are EXECUTION_INSIGHT, REASONING_TRACE, ARTIFACT (payload.summary and payload.data), HUMAN_PROBE and END_OF_ANSWER.

# Evidence

A full frame transcript of a rule-recommendation run with its probe answered (2026-09-27); a shim polling loop (2026-09-21)[^evidence]

[^evidence]: Field evidence
