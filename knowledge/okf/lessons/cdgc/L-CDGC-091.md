---
type: "IDMC Lesson"
title: "Mapping tasks are not catalog assets, and SQL inside a task hides lineage"
description: "CDI mapping tasks are not catalog assets, so CLAIRE finds nothing for a task name."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-091"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Mapping tasks are not catalog assets, and SQL inside a task hides lineage

CDI mapping tasks are not catalog assets, so CLAIRE finds nothing for a task name. Business logic kept in a source custom-query string is invisible to lineage below table level and shows as a two-box canvas; visual transformations (Joiners, Expressions, Aggregators) are what give column-level lineage.

# Evidence

CLAIRE 'no information found' for task names; audit of a copy-data pipeline[^evidence]

[^evidence]: Field evidence
