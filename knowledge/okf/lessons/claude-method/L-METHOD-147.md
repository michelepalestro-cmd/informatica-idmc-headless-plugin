---
type: "IDMC Lesson"
title: "Before quoting a DQ score, check that the profile's last completed run is newer than the table's last write: a planned overnight re-run had not happened and the swap had changed the table"
description: "Asked for the current profile of five tables, the session found the most recent scorecard was 1-2 days old."
tags: ["claude-method", "process"]
x-idmc-id: "L-METHOD-147"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-03"}]
stale_after: "2027-03-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Before quoting a DQ score, check that the profile's last completed run is newer than the table's last write: a planned overnight re-run had not happened and the swap had changed the table

Asked for the current profile of five tables, the session found the most recent scorecard was 1-2 days old. The 're-run at about 05:15Z' in the plan never took place, and the table had since been swapped and rebuilt, so every quoted score described a different table. One profiled table had never run at all. Rule: put each score next to its run's end time, plus the table's latest write time (max load timestamp, or the newest part's modification time). Mark a score stale when the write is newer. Read the run from the job, not the 'last run' pointer (see the lastRunKey gotcha). Refines [L-METHOD-041](../claude-method/L-METHOD-041.md).

# Evidence

Last profile runs 13:40-15:55Z on day 1; planned re-run on day 2 missing; 1 of 5 tables never profiled; the gold table was rebuilt later that night (2026-11-03)[^evidence]

[^evidence]: Field evidence
