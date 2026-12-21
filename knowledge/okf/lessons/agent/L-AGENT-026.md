---
type: "IDMC Lesson"
title: "An error that changes between attempts is deployment progress, not a new wall"
description: "While engines deploy (20+ minutes), connection tests fail with an error that moves down the stack: 'No running service ..."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-026"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An error that changes between attempts is deployment progress, not a new wall

While engines deploy (20+ minutes), connection tests fail with an error that moves down the stack: 'No running service ... Data_Integration_Server 77.*', then '... Connector_Service 21.*', then a timeout or a driver-level error. Each shift means the previous layer is fixed; wait and re-read instead of reconfiguring. Under host memory pressure the same rotation appears because the engine the handshake needs is being OOM-killed ([L-AGENT-052](../agent/L-AGENT-052.md)).

# Evidence

Observed error progression during a bring-up (2026-07-26)[^evidence]

[^evidence]: Field evidence
