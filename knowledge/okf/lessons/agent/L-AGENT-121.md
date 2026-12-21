---
type: "IDMC Lesson"
title: "Saving agent configuration restarts the Data Integration Server about 1.5 minutes later and kills every job on that agent, including other sessions' jobs"
description: "An address-verification tuning change (preload settings) had to go through the agent configuration form, whose save restarts DIS about 1.5-2 minutes later."
tags: ["agent", "gotcha"]
x-idmc-id: "L-AGENT-121"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Saving agent configuration restarts the Data Integration Server about 1.5 minutes later and kills every job on that agent, including other sessions' jobs

An address-verification tuning change (preload settings) had to go through the agent configuration form, whose save restarts DIS about 1.5-2 minutes later. Another session was running mastering jobs on the same agent, so the change was deferred. Before any agent configuration save, list running jobs on that agent across all sessions and lanes (activity monitor), and schedule the save in a drained window or announce it on the tracker. Refines [L-AGENT-088](../agent/L-AGENT-088.md).

# Evidence

AV tuning on a shared DQ agent deferred to avoid killing the parallel session's jobs (2026-11-01)[^evidence]

[^evidence]: Field evidence
