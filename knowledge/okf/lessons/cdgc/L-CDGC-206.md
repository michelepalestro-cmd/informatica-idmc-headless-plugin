---
type: "IDMC Lesson"
title: "The 'Databricks Notebooks' catalog source type is the full native Databricks (Unity Catalog) scanner"
description: "`Databricks Delta Lake` stays end-of-life (a create is refused, L-CDGC-188), but `Databricks Notebooks` is the current unified Databricks source despite its name (the vendor docs call it 'Databricks')."
tags: ["cdgc", "gotcha", "403"]
x-idmc-id: "L-CDGC-206"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The 'Databricks Notebooks' catalog source type is the full native Databricks (Unity Catalog) scanner

`Databricks Delta Lake` stays end-of-life (a create is refused, [L-CDGC-188](../cdgc/L-CDGC-188.md)), but `Databricks Notebooks` is the current unified Databricks source despite its name (the vendor docs call it 'Databricks'). Its Metadata Extraction configuration offers Filter Type Path / Table / AI Model / Workflow Job / Pipeline / Volume / Dashboard Path and a 'Databricks parameters' group with `databricks.lineageFromUnity` (Disabled / Enabled for filtered assets / Enabled for all assets) and `databricks.extractTagAssets`. Bound by `ConnectionId` to a native Databricks Delta connection, it cataloged a Unity Catalog schema's database, schema, tables, views and columns (the same objects a JDBC V2 source of that schema holds) and derived view-on-table and view-on-view lineage from the view SQL with no curated edges. A metric view is cataloged as a Table and gets no edge to its source table (the metric-view YAML is not parsed; metric views are announced for the October 2026 scanner release). Unity Catalog lineage needs the scan user to read `system.access.table_lineage` and `column_lineage`: without USE SCHEMA on `system.access` the scanner logs 'System tables are not present, will proceed with API fetch', and `/api/2.0/lineage-tracking/table-lineage` then answered 403 'does not have permission to query table' even for the table owner. Every object is flagged and the job ends PARTIAL_COMPLETED although the metadata is complete. A metastore or account admin grants USE SCHEMA on `system.access` and SELECT on the two lineage tables. Create body: typeOptions 'Databricks Notebooks Connection OptionGroup'; Metadata Extraction typeCapability groups 'Metadata Filter Config' (Table, Pattern, '<catalog>.<schema>.*'), 'Databricks parameters', 'Scanner Configuration Options' and 'Partitioned File Configuration' (201 on the first POST). Prefer it to a JDBC V2 source for Databricks: no driver shim, and view lineage is derived.

# Evidence

full paged datasourceTypes read (105) and capability configuration reads; multipart create 201; scan PARTIAL_COMPLETED with Lineage Discovery COMPLETED; catalog search and asset lineage reads; scanner Sync and debug logs on the agent; a direct lineage-tracking API call answering 403 (2026-10-19); a second native source that replaced a JDBC V2 source derived view-on-view lineage from the SQL and again cataloged the metric view as a Table (2026-10-19); vendor docs, Metadata Command Center 'Databricks Sources' (Sept 2026)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-188](../cdgc/L-CDGC-188.md)
