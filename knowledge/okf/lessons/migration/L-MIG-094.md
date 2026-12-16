---
type: "IDMC Lesson"
title: "Audit a previous automated build before extending it: count mappings, read full-run history, check lineage is real, and confirm each stage ran on the intended entity"
description: "A pipeline built earlier by another coding agent looked busy but delivered little: hundreds of one-per-table mappings with all logic in source SQL, run ids typed into expressions by hand, address verification run agains…"
tags: ["migration", "process"]
x-idmc-id: "L-MIG-094"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-11-01"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Audit a previous automated build before extending it: count mappings, read full-run history, check lineage is real, and confirm each stage ran on the intended entity

A pipeline built earlier by another coding agent looked busy but delivered little: hundreds of one-per-table mappings with all logic in source SQL, run ids typed into expressions by hand, address verification run against a national address-point table instead of the entity table, no golden records at all, and every full-scale workflow failed while only pilot slices landed. Before adding to an inherited build: inventory objects by pattern, read the full-run history (not the pilot runs), check lineage columns come from runtime variables, and sample the output of each stage against the entity it was meant to process. The audit collapsed the build to about 8 mappings. Refines [L-CDI-115](../cdi/L-CDI-115.md).

# Evidence

357 mappings / 354 tasks / 149 workflows with 16 MB of task SQL; 222 mappings with hand-typed run ids; 0 entity addresses verified; hundreds of millions of rows and no golden record; all 62 full archive workflows 'Aborted by agent disconnection'; 6 real patterns -> ~8 mappings and 12.6 KB of SQL; 2 forgotten schedules still burning jobs[^evidence]

[^evidence]: Field evidence
