---
type: "IDMC Lesson"
title: "Splitting a pipeline into many small mapping tasks costs about 30 s of start-up per task in a linear taskflow"
description: "Rebuilding a document pipeline as 8 small mappings (one per stage folder, 3 to 10 transformations each, easy to show in the designer) instead of fewer large ones moved the end-to-end time from about 3.5 to about 4.5-4.7…"
tags: ["cdi", "perf"]
x-idmc-id: "L-CDI-300"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-07"}]
stale_after: "2027-02-04"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Splitting a pipeline into many small mapping tasks costs about 30 s of start-up per task in a linear taskflow

Rebuilding a document pipeline as 8 small mappings (one per stage folder, 3 to 10 transformations each, easy to show in the designer) instead of fewer large ones moved the end-to-end time from about 3.5 to about 4.5-4.75 minutes with the same data: each extra task added roughly 30 s of session start-up regardless of rows. Choose the split deliberately: small mappings for readability, few mappings (or a DAG with concurrency, [L-MIG-056](../migration/L-MIG-056.md)) for speed. Refines [L-MIG-056](../migration/L-MIG-056.md).

# Evidence

Two full runs of the 8-step taskflow: 286 s and 260 s, against about 210 s before the split, same outputs (2026-10-07)[^evidence]

[^evidence]: Field evidence
