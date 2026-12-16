---
type: "IDMC Lesson"
title: "Never run a whole-table ALL_ROWS profile or read on a billion-row registry of blob chunks over JDBC: it is a few hundred GB"
description: "A model registry table held over a billion rows, most of them dataset snapshots and base64 artifact chunks averaging about 25 MB each."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-296"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-04"}]
stale_after: "2027-03-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Never run a whole-table ALL_ROWS profile or read on a billion-row registry of blob chunks over JDBC: it is a few hundred GB

A model registry table held over a billion rows, most of them dataset snapshots and base64 artifact chunks averaging about 25 MB each. An ALL_ROWS profile of it would have pulled a few hundred GB through the JDBC V2 reader. Profile model, version and evaluation rows in full and only a fixed fraction of snapshot and chunk rows (here 1/4096), and before moving such a table through IDMC test whether one JDBC V2 string field carries a chunk that size or whether chunks must shrink. Refines [L-DQ-128](../dq-profiling/L-DQ-128.md).

# Evidence

Over a billion rows; a sample of about 1.5M rows profiled; about 11 GB of base64 over a few hundred chunks (2026-11-02/11-04)[^evidence]

[^evidence]: Field evidence
