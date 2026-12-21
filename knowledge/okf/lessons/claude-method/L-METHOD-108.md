---
type: "IDMC Lesson"
title: "BI and dashboard verification traps"
description: "A PDF export's text layer can list bar-chart values in reverse order and hide clipped text: rasterize the page and read the image."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-108"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# BI and dashboard verification traps

A PDF export's text layer can list bar-chart values in reverse order and hide clipped text: rasterize the page and read the image. "One dashboard per area with drill-down" means collapsible rows in one dashboard, not a folder of linked dashboards. Retire an old dashboard stack additively (panel-by-panel parity port, relabel, redirect, keep the old one until the owner approves). Stop alert spam at the root (dead collectors, SLAs aligned with real cadence, empty-by-design sources classified as no-activity, every alert channel found). Publish a freshness contract per catalog aspect so no one treats a catalog as a live data source.

# Evidence

A false 'broken histogram' disproved by reading the image; alert storms quieted at the root[^evidence]

[^evidence]: Field evidence
