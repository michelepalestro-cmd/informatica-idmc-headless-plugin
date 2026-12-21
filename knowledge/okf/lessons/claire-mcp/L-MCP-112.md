---
type: "IDMC Lesson"
title: "Driving the managed agent routes: nested envelope, cursor polling from '0', TOKEN fragments, probe_message, upload retries"
description: "Every agent tool argument goes inside a nested inner JSON-RPC envelope, and results are nested the same way (unwrap as in L-MCP-030)."
tags: ["claire-mcp", "route", "409"]
x-idmc-id: "L-MCP-112"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Driving the managed agent routes: nested envelope, cursor polling from '0', TOKEN fragments, probe_message, upload retries

Every agent tool argument goes inside a nested inner JSON-RPC envelope, and results are nested the same way (unwrap as in [L-MCP-030](../claire-mcp/L-MCP-030.md)). After the submit, poll `get_skill_execution_updates` with `cursor` starting at "0" and feed back `pagination.cursor` ([L-MCP-044](../claire-mcp/L-MCP-044.md)). The answer streams as TOKEN items whose `content` fragments you concatenate, plus ARTIFACT items carrying GridView data; a HUMAN_PROBE arrives with its question in `probe_message`, and you answer it in the same conversation ('Yes, proceed with the plan.'). For a file, `request_upload_url` returns a single-use PUT URL: the PUT can still answer 409 (the preflight race, [L-DQ-072](../dq-profiling/L-DQ-072.md)), so request a fresh URL and retry; two retries were enough.

# Evidence

Full transcripts of 13 agent calls, including a probe answered and an upload that needed retries[^evidence]

[^evidence]: Field evidence
