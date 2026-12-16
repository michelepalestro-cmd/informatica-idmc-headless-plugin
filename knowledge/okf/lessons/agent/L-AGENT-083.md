---
type: "IDMC Lesson"
title: "An engine reading RUNNING is usable, so the connection test should pass"
description: "`agentEngineStatus.status == RUNNING` was treated as proof the engine could serve work."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-083"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
status: "deprecated"
superseded_by: "/lessons/agent/L-AGENT-023.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An engine reading RUNNING is usable, so the connection test should pass

`agentEngineStatus.status == RUNNING` was treated as proof the engine could serve work. RUNNING is a deployment signal only; the router refused while the API said RUNNING. Was believed until 2026-07-26; overturned by [L-AGENT-023](../agent/L-AGENT-023.md).

# Evidence

RUNNING vs router refusal (2026-07-26)[^evidence]

[^evidence]: Field evidence
