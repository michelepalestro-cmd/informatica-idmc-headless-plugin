---
type: "IDMC Lesson"
title: "CLAIRE argument rules that silently lose context"
description: "Omit conversation_id on the first call and never invent one: the server mints it at response.context.conversation_id."
tags: ["claire-mcp", "gotcha"]
x-idmc-id: "L-MCP-036"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE argument rules that silently lose context

Omit conversation_id on the first call and never invent one: the server mints it at response.context.conversation_id. Pass that exact value on every follow-up, because omitting it silently starts a new session and drops all prior context. Use conversation_id or history (a list of {role, content}), never both. artifacts may contain only names CLAIRE already returned. Vague prompts come back as a HUMAN_PROBE; reasoning=true exposes why (REASONING_TRACE items) and events=true exposes what ran (EXECUTION_INSIGHT items).

# Evidence

Live tool schemas; testing confirmed the context loss[^evidence]

[^evidence]: Field evidence
