---
type: "IDMC Lesson"
title: "Governance and usage dashboards from catalog counts and warehouse governance views"
description: "A governance dashboard that works headless combines: an open-issues notice board (DQ violations, policy gaps, staleness) ordered by severity and age; DQ rules by dimension; catalog coverage widgets from search counts (t…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-107"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Governance and usage dashboards from catalog counts and warehouse governance views

A governance dashboard that works headless combines: an open-issues notice board (DQ violations, policy gaps, staleness) ordered by severity and age; DQ rules by dimension; catalog coverage widgets from search counts (tables indexed, columns profiled and classified, glossary terms, keys, Marketplace products); and a KPI row (open and critical counts, DQ pass rate). Asset-growth analytics come from periodic snapshots of per-table row, column and byte counts by layer. User adoption (who searches, opens or curates) needs an IDMC audit-log activity feed exported to the warehouse, which does not land by itself. Native CDGC custom widgets are UI personalization; this pattern is shareable and read-only.

# Evidence

Dashboards live with all SQL pre-validated; 6 snapshots showed catalog growth[^evidence]

[^evidence]: Field evidence
