---
type: "IDMC Lesson"
title: "The Databricks Delta Lake catalog source type is end-of-life: a create is refused"
description: "`datasourceTypes` lists `Databricks Delta Lake` with `endOfLife: true` (bound to Databricks Delta connections); a create answers 500 'Informatica dropped support for DataSourceType Databricks Delta Lake'."
tags: ["cdgc", "gotcha", "500"]
x-idmc-id: "L-CDGC-188"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
status: "deprecated"
superseded_by: "/lessons/cdgc/L-CDGC-206.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Databricks Delta Lake catalog source type is end-of-life: a create is refused

`datasourceTypes` lists `Databricks Delta Lake` with `endOfLife: true` (bound to Databricks Delta connections); a create answers 500 'Informatica dropped support for DataSourceType Databricks Delta Lake'. The only other Databricks type, `Databricks Notebooks`, catalogs notebooks, not Unity Catalog tables or views. So there is no Databricks physical source to MERGE a Databricks connection reference onto: lineage shows the Databricks tables an IDMC task writes as referenced nodes, and view-on-table lineage inside Databricks is not derived. Page `datasourceTypes` with offset (100 per page; totalElements 105 seen) before concluding a type is absent.

# Evidence

multipart create on the catalog-source-management API and a full paged datasourceTypes read (2026-10-12)[^evidence]

[^evidence]: Field evidence
