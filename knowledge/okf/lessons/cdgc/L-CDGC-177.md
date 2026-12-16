---
type: "IDMC Lesson"
title: "PostgreSQL catalog source: Filter Type 'Tables' catalogs no views, and 'All' also pulls every stored procedure; give each include value one filter group per type (Tables, Views)"
description: "In a PostgreSQL catalog source, a Metadata Extraction include filter (`Filter Pivot` Include Metadata, `Filter Value` <schema>.*) with `Filter Type` 'Tables' catalogs base tables only: every view in the included schemas…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-177"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# PostgreSQL catalog source: Filter Type 'Tables' catalogs no views, and 'All' also pulls every stored procedure; give each include value one filter group per type (Tables, Views)

In a PostgreSQL catalog source, a Metadata Extraction include filter (`Filter Pivot` Include Metadata, `Filter Value` <schema>.*) with `Filter Type` 'Tables' catalogs base tables only: every view in the included schemas is silently missing, with no warning in the scan. Switching the filter type to 'All' brings the views in, but it also extracts every stored procedure and function, with its body, into the catalog. To get tables and views and nothing else, add two filter groups per include value, one with `Filter Type` 'Tables' and one with 'Views'. A later metadata-only scan with that filter removes the procedures an 'All' scan added (`Metadata Change Option` Delete). Before you trust a PostgreSQL source's lineage or glossary links to a view, count its View assets: zero is this gotcha, not an empty schema.

# Evidence

8 PostgreSQL sources with 'Tables' filters held 0 View assets although their schemas contain views; one source scanned with 'All' cataloged 119 stored procedures; after one metadata-only rescan with Tables + Views groups: 67 tables and views, 0 procedures[^evidence]

[^evidence]: Field evidence
