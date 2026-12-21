---
type: "IDMC Lesson"
title: "Sub-org runtime environments inherited from the parent show zero agents"
description: "A sub-org can inherit all its runtime environments from its parent; they show zero agents until an agent is installed in the sub-org itself."
tags: ["agent", "gotcha", "APP_105060"]
x-idmc-id: "L-AGENT-038"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sub-org runtime environments inherited from the parent show zero agents

A sub-org can inherit all its runtime environments from its parent; they show zero agents until an agent is installed in the sub-org itself. Do not bind a sub-org connection to the parent's shared runtime environment: it creates with 200 and its test error changes from APP_105060 to `error [error [null]]`, which looks like progress but is identical for a bogus host, so nothing was attempted.

# Evidence

Bogus-host control (2026-07-26); four inherited REs with zero agents (2026-07-25)[^evidence]

[^evidence]: Field evidence
