---
type: "IDMC Lesson"
title: "Page with a stable sort and dedupe; free-text results are not stable handles"
description: "Search is Elasticsearch-backed and relevance-ranked."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-078"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Page with a stable sort and dedupe; free-text results are not stable handles

Search is Elasticsearch-backed and relevance-ranked. Deep paging with `from`/`size` and no stable sort returned overlapping pages (114 duplicates and 114 missing rows in a 7,464-column extract). Request one page larger than the per-source total or add a stable sort key, dedupe by `core.identity`, and reconcile the distinct count with the known total. The same free-text query can return different hits and order across runs, so never cache "the top hit" as a handle: resolve by exact externalId or name at use time.

# Evidence

Distinct count matched 7,464 after the fix (2026-07-13); differing hits across runs (2026-07-26)[^evidence]

[^evidence]: Field evidence
