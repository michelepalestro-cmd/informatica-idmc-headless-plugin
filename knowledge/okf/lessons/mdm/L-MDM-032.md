---
type: "IDMC Lesson"
title: "Reconcile what the MDM runtime already holds before a bulk ingest"
description: "A runtime can already contain active master records from earlier match/merge runs or seeds."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-032"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-05"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-05"}]
stale_after: "2026-11-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Reconcile what the MDM runtime already holds before a bulk ingest

A runtime can already contain active master records from earlier match/merge runs or seeds. Before ingesting a new population, reconcile the runtime against your source of truth and check that the search-reindex job is not wedged; otherwise you create duplicate or conflicting masters, or records that never show in search.

# Evidence

hundreds of active runtime masters versus a 19-row source population (2026-07-05)[^evidence]

[^evidence]: Field evidence
