---
type: "IDMC Lesson"
title: "Verify the data premise before designing a survivorship demo"
description: "Before promising that MDM reconciles source A against source B, measure whether the sources actually diverge (sample fields across many records, count keys with more than one source version)."
tags: ["mdm", "process"]
x-idmc-id: "L-MDM-045"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify the data premise before designing a survivorship demo

Before promising that MDM reconciles source A against source B, measure whether the sources actually diverge (sample fields across many records, count keys with more than one source version). Byte-identical mirrors give match/merge nothing to resolve. Treat heterogeneous opaque ids as exact-match keys only (never parse them), and keep a separate field map per source.

# Evidence

0 divergence across 800 records x 22 fields in a two-store mirror (2026-08-03)[^evidence]

[^evidence]: Field evidence
