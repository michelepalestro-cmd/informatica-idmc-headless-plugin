---
type: "IDMC Lesson"
title: "Agent-health alert rules need a scheduled exporter and LF textfiles"
description: "An exporter script plus loaded alert rules still gives an empty series if nothing runs the exporter."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-029"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Agent-health alert rules need a scheduled exporter and LF textfiles

An exporter script plus loaded alert rules still gives an empty series if nothing runs the exporter. Schedule it (for example every 5 min), write the node_exporter textfile atomically with LF line endings (CRLF breaks the textfile collector), check for one non-empty series per agent, and inject a synthetic agent-down event to prove delivery end to end.

# Evidence

Empty series fixed; synthetic agent-down alert delivered (2026-07-04)[^evidence]

[^evidence]: Field evidence
