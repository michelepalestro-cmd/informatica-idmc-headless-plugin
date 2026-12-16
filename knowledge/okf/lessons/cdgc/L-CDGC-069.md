---
type: "IDMC Lesson"
title: "Propagate PII classifications down lineage with a worklist script"
description: "Where derived columns (downstream marts, a second warehouse) lack classifications, walk lineage from classified source columns, propose the same class for each derived column, review the worklist and apply it (today wit…"
tags: ["cdgc", "process"]
x-idmc-id: "L-CDGC-069"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-07-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Propagate PII classifications down lineage with a worklist script

Where derived columns (downstream marts, a second warehouse) lack classifications, walk lineage from classified source columns, propose the same class for each derived column, review the worklist and apply it (today with the dataClassification PATCH, [L-CDGC-060](../cdgc/L-CDGC-060.md)).

# Evidence

155 propagated classifications proposed[^evidence]

[^evidence]: Field evidence
