---
type: "IDMC Lesson"
title: "Drive CLAIRE GPT with a scripted browser when no MCP route answers"
description: "From a host outside any enterprise proxy, a headless-browser harness logs in fresh (or refreshes its saved state before a batch), reads prompts from a JSON file, opens a new conversation per prompt, auto-clicks 'proceed…"
tags: ["claire-mcp", "recipe"]
x-idmc-id: "L-MCP-065"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Drive CLAIRE GPT with a scripted browser when no MCP route answers

From a host outside any enterprise proxy, a headless-browser harness logs in fresh (or refreshes its saved state before a batch), reads prompts from a JSON file, opens a new conversation per prompt, auto-clicks 'proceed', waits until the busy text including its trailing dots ('Analyzing concepts...') is gone, and saves the answer and a screenshot per prompt. Matching the busy text without the dots made one harness exit early.

# Evidence

70 CLAIRE runs recorded (2026-09-28/29)[^evidence]

[^evidence]: Field evidence
