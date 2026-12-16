---
type: "IDMC Lesson"
title: "Process Server can take up to 20 minutes to reach subState 0; the details 'customized' flag marks custom rows only"
description: "A maintained CLI's blocking start/restart timed out at 300 s while Process Server was still starting, and its default wait was raised to 1,200 s (stop keeps 300 s); poll for RUNNING with subState '0', where '-1' is init…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-139"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Process Server can take up to 20 minutes to reach subState 0; the details 'customized' flag marks custom rows only

A maintained CLI's blocking start/restart timed out at 300 s while Process Server was still starting, and its default wait was raised to 1,200 s (stop keeps 300 s); poll for RUNNING with subState '0', where '-1' is initializing and '2' is starting. In `GET /api/v2/agent/details/<id>?onlyStatus=false`, the per-property `customized` flag marks only Custom Configuration rows, not standard properties whose value was overridden; compute 'overridden' yourself by comparing value with default (after normalising line endings and trailing whitespace, [L-AGENT-128](../agent/L-AGENT-128.md)). Refines [L-AGENT-125](../agent/L-AGENT-125.md)'s 300 s deadline.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
