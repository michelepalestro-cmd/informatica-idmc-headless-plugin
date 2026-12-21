---
type: "IDMC Lesson"
title: "CLAIRE poll sentinels and what to do with each"
description: "ANSWER: is the final JSON with responseType=FINAL_BUNDLE carrying artifact, plan and human_probe: render it and stop."
tags: ["claire-mcp", "process"]
x-idmc-id: "L-MCP-035"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CLAIRE poll sentinels and what to do with each

ANSWER: is the final JSON with responseType=FINAL_BUNDLE carrying artifact, plan and human_probe: render it and stop. PROBE: means CLAIRE needs clarification (usually a vague prompt): ask the human and stop. done means finished: stop. Error: `<msg>` means report it and stop; do not retry blindly. 'Still working...' means poll again silently. Any other text is live progress: show it verbatim and keep polling.

# Evidence

Live tool schemas[^evidence]

[^evidence]: Field evidence
