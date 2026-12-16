---
type: "IDMC Lesson"
title: "A JDBC catalog source over Databricks Unity Catalog: filter <schema>.*, and ConnCatalog in the URL, or it finds nothing"
description: "On a JDBC catalog source bound to a Databricks JDBC V2 connection, a three-part filter `<catalog>.<schema>.*` matched nothing, and without `ConnCatalog=<catalog>` in the URL the scanner treated the Unity Catalog catalog…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-218"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-17"}]
stale_after: "2027-02-14"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A JDBC catalog source over Databricks Unity Catalog: filter <schema>.*, and ConnCatalog in the URL, or it finds nothing

On a JDBC catalog source bound to a Databricks JDBC V2 connection, a three-part filter `<catalog>.<schema>.*` matched nothing, and without `ConnCatalog=<catalog>` in the URL the scanner treated the Unity Catalog catalog as a schema. With ConnCatalog (and ConnSchema) in the URL and the filter `<schema>.*`, the scan cataloged database <catalog> / schema <schema> with its tables, views and columns. Under load, uploads to the metadata staging service can time out once: retry the scan before changing it.

# Evidence

Empty scans with the 3-part filter; complete scan (2 tables, 3 views, columns) with the 2-part filter (2026-10-17)[^evidence]

[^evidence]: Field evidence
