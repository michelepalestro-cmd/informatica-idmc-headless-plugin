---
type: "IDMC Lesson"
title: "Stopping another session's jobs does not stop their schedules: two enabled schedules with no owner were set to fire again"
description: "Three sessions received overlapping directives for one IDMC project."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-135"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-01"}]
stale_after: "2027-03-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stopping another session's jobs does not stop their schedules: two enabled schedules with no owner were set to fire again

Three sessions received overlapping directives for one IDMC project. One stopped 12 running jobs and a workflow of an earlier build through the API, while another created new mappings in folders whose numeric prefixes collided with the old ones; the two schedules that drove the stopped workflows stayed enabled, so they would fire again at the next boundary. Before any session writes, settle one owner per folder and object family in a coordination file (owner, folders, mapgen profile, state directory, 'will not touch' list); when stopping jobs, also unbind or disable their schedules (with a backup of the workflow body) and read the schedule back at the next boundary ([L-METHOD-040](../claude-method/L-METHOD-040.md)). Refines [L-METHOD-060](../claude-method/L-METHOD-060.md). Newer evidence: [L-DQ-162](../dq-profiling/L-DQ-162.md).

# Evidence

12 jobs stopped at 06:12Z; 2 schedules still enabled afterwards; ownership file written at 06:35Z (2026-11-01)[^evidence]

[^evidence]: Field evidence
