---
type: "IDMC Lesson"
title: "CLAIRE GPT has no public chat REST API: use the UI"
description: "CLAIRE GPT's conversational skills (discovery, NL-to-SQL with Show Code, documentation research, mapping generation) are used through the Agentic Data Management chat UI."
tags: ["claire-mcp", "route"]
x-idmc-id: "L-MCP-051"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE GPT has no public chat REST API: use the UI

CLAIRE GPT's conversational skills (discovery, NL-to-SQL with Show Code, documentation research, mapping generation) are used through the Agentic Data Management chat UI. No REST create or chat route exists under /data360/claire-gpt/* (all 404), and the conversation API observed behind the UI (`claire-gpt-api.<domain>/.../claire-conversation-session/api/v2/conversations`) is internal and undocumented. At volume CLAIRE GPT consumes LLM credits; single author or demo queries are small.

# Evidence

Live UI query HTTP 201 with a Reasoning step and a grounding card; 404s on the data360 routes[^evidence]

[^evidence]: Field evidence
