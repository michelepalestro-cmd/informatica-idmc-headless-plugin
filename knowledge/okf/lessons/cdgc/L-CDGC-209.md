---
type: "IDMC Lesson"
title: "A Tableau published data source that holds a Hyper extract is cataloged as a referenced <name>.hyper/Extract dataset"
description: "When a workbook connects to a published data source whose content is a Hyper extract (for example one a Tableau V3 task publishes), the Tableau scanner downloads it, logs 'Published data source file is not available; li…"
tags: ["cdgc", "fact"]
x-idmc-id: "L-CDGC-209"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Tableau published data source that holds a Hyper extract is cataloged as a referenced <name>.hyper/Extract dataset

When a workbook connects to a published data source whose content is a Hyper extract (for example one a Tableau V3 task publishes), the Tableau scanner downloads it, logs 'Published data source file is not available; lineage may be simplified', and does not create a Tableau DataSource asset named after it. The workbook's embedded data source gets an inbound hop from a reference `core.DataSet` named `Extract`, located under a reference `core.DataSource` `extract_<a>_<b>_{<GUID>}_<name>.hyper` (> `<name>.hyper` > `Extract`, with its columns as `core.DataElement`). Point curated edges at that `Extract` dataset. Its external id carries the extract GUID, so after the data source is republished and rescanned, resolve it again (the one with an outbound hop to a workbook data source) before writing edges.

# Evidence

Tableau scan of a workbook reading a published extract data source; asset and lineage reads (2026-10-19)[^evidence]

[^evidence]: Field evidence
