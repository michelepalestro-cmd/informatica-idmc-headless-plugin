---
type: "IDMC Lesson"
title: "Live dashboards read the real-time layer, so a fix made only in the batch layer does not reach them"
description: "When a dashboard reads real-time views over the change stream and a batch mapping builds the governed tables, a correction applied in only one layer (for example a dedupe key) leaves the dashboard unchanged."
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-065"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Live dashboards read the real-time layer, so a fix made only in the batch layer does not reach them

When a dashboard reads real-time views over the change stream and a batch mapping builds the governed tables, a correction applied in only one layer (for example a dedupe key) leaves the dashboard unchanged. Find which layer each tile reads before calling a data fix done, and verify the tile's own query, not the table you changed.

# Evidence

batch table had the new customer record; the dashboard's real-time view did not until its key changed[^evidence]

[^evidence]: Field evidence
