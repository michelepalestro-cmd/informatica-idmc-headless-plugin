---
type: "IDMC Lesson"
title: "Queued is normal for large MDM jobs, and a stopped job cannot be restarted"
description: "When a step lacks resources MDM moves the job from Running to Queued; with the thresholds in L-MDM-034 this is expected behaviour, not a failure."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-035"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Queued is normal for large MDM jobs, and a stopped job cannot be restarted

When a step lacks resources MDM moves the job from Running to Queued; with the thresholds in [L-MDM-034](../mdm/L-MDM-034.md) this is expected behaviour, not a failure. A stopped job cannot be restarted or resumed, and its data may be partially processed. Download rejected records within 7 days. A system Resolve Long-Running Operations job completes create, update and delete operations that timed out.

# Evidence

Customer 360 guide pp.246-247 [doc][^evidence]

[^evidence]: Field evidence
