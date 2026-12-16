---
type: "IDMC Lesson"
title: "Copy-data template tasks with an object source (no custom query) give column-level lineage"
description: "Tasks on the copy-data template that name a source object and a target object, with no `customQuery`, produced column-level lineage through an IICS source with Lineage Discovery: source field > task Calculation > target…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-191"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Copy-data template tasks with an object source (no custom query) give column-level lineage

Tasks on the copy-data template that name a source object and a target object, with no `customQuery`, produced column-level lineage through an IICS source with Lineage Discovery: source field > task Calculation > target column, one per field. The 'two-box canvas, logic invisible' limit of [L-CDI-115](../cdi/L-CDI-115.md) / [L-CDGC-091](../cdgc/L-CDGC-091.md) applies to tasks that carry SQL in `customQuery`, not to object-to-object copies.

# Evidence

IICS source scan of six copy-data tasks, asset lineage segment reads (2026-10-12)[^evidence]

[^evidence]: Field evidence
