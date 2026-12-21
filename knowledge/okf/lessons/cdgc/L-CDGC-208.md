---
type: "IDMC Lesson"
title: "Curated lineage takes a task only as the target: dataset -> task with core.DataSetDataProcess; task -> dataset is refused"
description: "On the ccgf-contentv2 publish (L-CDGC-179), `type: core.DataSetDataProcess` (the association the IICS scanner writes for table <-> task hops) accepts a dataset as source and a MappingTaskInstance as target (201)."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-208"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Curated lineage takes a task only as the target: dataset -> task with core.DataSetDataProcess; task -> dataset is refused

On the ccgf-contentv2 publish ([L-CDGC-179](../cdgc/L-CDGC-179.md)), `type: core.DataSetDataProcess` (the association the IICS scanner writes for table <-> task hops) accepts a dataset as source and a MappingTaskInstance as target (201). The opposite direction is refused with INVALID_RELATIONSHIP_CLASS_TYPE for a task instance, a mapping task or a mapping as source, toward a relational table, a Tableau data source or a referenced dataset, under core.DataSetDataProcess, core.DataSetDataFlow and core.DataProcessDataFlow; internal identities change nothing. Only the scanner writes task -> dataset. So when a scanner drops a task's writer ([L-CDGC-189](../cdgc/L-CDGC-189.md)), publish dataset -> task (the read) and draw the write as dataset -> dataset with core.DataSetDataFlow; an upstream walk then skips the task. Also: a multi-item 207 does not return items in request order and the items carry no from/to, so publish one item per call when you record results; RELATIONSHIP_ALREADY_EXISTS (403) means the edge is there. Refines [L-CDGC-179](../cdgc/L-CDGC-179.md) ('a task instance cannot be an endpoint').

# Evidence

probes on one org: dataset -> task 201; task/mapping task/mapping -> 4 target classes x 3 associations all 400 INVALID_RELATIONSHIP_CLASS_TYPE; 15 other association names INVALID_REQUEST_PARAM (2026-10-19)[^evidence]

[^evidence]: Field evidence
