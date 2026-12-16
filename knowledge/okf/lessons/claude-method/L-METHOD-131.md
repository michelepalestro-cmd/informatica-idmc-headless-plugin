---
type: "IDMC Lesson"
title: "Six parallel audit subagents declared governance absent because they never found the cron-driven DQ system: inventory schedulers before concluding something is missing"
description: "A six-subagent audit of a warehouse host reported that DQ governed only about 45 demo rows, DQ was single-partition and lineage absent, and recommended 'running the DQ job across all partitions'."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-131"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-02"}]
stale_after: "2026-11-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Six parallel audit subagents declared governance absent because they never found the cron-driven DQ system: inventory schedulers before concluding something is missing

A six-subagent audit of a warehouse host reported that DQ governed only about 45 demo rows, DQ was single-partition and lineage absent, and recommended 'running the DQ job across all partitions'. Live recon the same day found a mature nightly per-partition gate system under a root home directory and an ingest SQL folder (nearly every partition, about 100M rows, no failing gate), and the column the audit read as a DQ output was a vestigial upstream source field: backfilling it would have fabricated flags. Before concluding that a capability is absent, list crontabs, systemd timers, scheduler DAGs and IDMC schedules on every host, and grep the scripts for the table names; give the audit's headline to a refute-only verifier ([L-METHOD-046](../claude-method/L-METHOD-046.md)). Refines [L-METHOD-046](../claude-method/L-METHOD-046.md).

# Evidence

3 of the audit's 4 headline findings reversed by live recon (2026-08-02)[^evidence]

[^evidence]: Field evidence
