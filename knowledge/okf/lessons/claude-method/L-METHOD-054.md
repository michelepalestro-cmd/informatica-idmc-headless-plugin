---
type: "IDMC Lesson"
title: "Fix at the source: scheduled rebuilds wipe manual fixes"
description: "When a pipeline rebuilds its outputs on a schedule, a manual fix to an output table is gone at the next run and can regress silently."
tags: ["claude-method", "law"]
x-idmc-id: "L-METHOD-054"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fix at the source: scheduled rebuilds wipe manual fixes

When a pipeline rebuilds its outputs on a schedule, a manual fix to an output table is gone at the next run and can regress silently. Put the durable fix in the pipeline SQL, configuration or seed data (for IDMC, in the task's `customQuery` or in the mapping), then verify that it survives a rebuild.

# Evidence

A 15-minute rebuild cycle erased ad-hoc overrides[^evidence]

[^evidence]: Field evidence
