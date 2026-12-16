---
type: "IDMC Lesson"
title: "Alert on real engine failures only, not on transient states"
description: "Treat RESTARTING and DEPLOYING as transients and RUNNING-while-desired-STOPPED as not an outage; alert only on STOPPED or FAILED when `desiredStatus` is RUNNING, and on a RESTARTING loop that persists across restart cyc…"
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-028"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Alert on real engine failures only, not on transient states

Treat RESTARTING and DEPLOYING as transients and RUNNING-while-desired-STOPPED as not an outage; alert only on STOPPED or FAILED when `desiredStatus` is RUNNING, and on a RESTARTING loop that persists across restart cycles. Counting transients as unhealthy made critical alerts flap.

# Evidence

Flapping stopped (2026-07-05); a persistent RESTARTING loop seen on two agents (2026-07-04)[^evidence]

[^evidence]: Field evidence
