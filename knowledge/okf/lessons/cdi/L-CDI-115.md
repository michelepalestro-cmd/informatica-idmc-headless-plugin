---
type: "IDMC Lesson"
title: "Copy-data template tasks are not real mappings; audit for the sprawl patterns"
description: "Tasks on `dsst__copy_data_new_tgt` keep all their logic in `customQuery` strings."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-115"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Copy-data template tasks are not real mappings; audit for the sprawl patterns

Tasks on `dsst__copy_data_new_tgt` keep all their logic in `customQuery` strings. An org can hold hundreds of tasks and zero designer mappings: empty two-box canvases, logic invisible to lineage and CLAIRE. Audit for: - land and raw as two tasks per table; - two pipelines reading the same source; - subset lanes that duplicate the full lane; - unscheduled shadow copies; - read-back chains before child upserts. Newer evidence: [L-MIG-094](../migration/L-MIG-094.md).

# Evidence

a read-only audit parsed every task JSON in an export: 159/159 on the template, 0 real mappings[^evidence]

[^evidence]: Field evidence
