---
type: "IDMC Lesson"
title: "Job-history counts include runs of objects that no longer exist"
description: "Job totals in the monitoring views can be dominated by old runs of deleted objects."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-019"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Job-history counts include runs of objects that no longer exist

Job totals in the monitoring views can be dominated by old runs of deleted objects. Filter by object and date before using job counts as evidence.

# Evidence

930 of the last 1,000 job-history rows belonged to deleted test objects[^evidence]

[^evidence]: Field evidence
