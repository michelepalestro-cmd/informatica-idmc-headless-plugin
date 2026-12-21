---
type: "IDMC Lesson"
title: "A task whose target is the Tableau V3 connector gets no lineage from an IICS source"
description: "The IICS scanner log shows 'Unknown writer type: TableauV3_extracts Writer' and then 'Analysing lineage for Graph ..."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-189"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A task whose target is the Tableau V3 connector gets no lineage from an IICS source

The IICS scanner log shows 'Unknown writer type: TableauV3_extracts Writer' and then 'Analysing lineage for Graph ... Inputs: 1, Outputs: 0': the target is dropped and the task's asset has zero lineage hops, upstream as well as downstream (its source dataset is not created either). Tasks writing to relational targets in the same project got full column-level lineage in the same scan. Read the agent's Metadata_Foundation_Agent workspace log `<source>_Sync.log` for 'Unknown writer type' when one task of a project shows no lineage.

# Evidence

scanner Sync log on the agent and the asset lineage segment of each task (2026-10-12)[^evidence]

[^evidence]: Field evidence
