---
type: "IDMC Lesson"
title: "The Databricks connector sends a source custom query verbatim: a Unity Catalog metric view can be read with MEASURE() directly"
description: "A mapping source on the Databricks connector with a custom query such as `SELECT <dim>, CAST(MEASURE(`<measure>`) AS DOUBLE) AS <col> FROM <catalog>.<schema>.<metric_view> GROUP BY ALL` (also a UNION ALL of a total and…"
tags: ["cdi", "fact", "DATABRICKSDELTA_10000"]
x-idmc-id: "L-CDI-249"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-21"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-21"}]
stale_after: "2027-02-18"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Databricks connector sends a source custom query verbatim: a Unity Catalog metric view can be read with MEASURE() directly

A mapping source on the Databricks connector with a custom query such as `SELECT <dim>, CAST(MEASURE(`<measure>`) AS DOUBLE) AS <col> FROM <catalog>.<schema>.<metric_view> GROUP BY ALL` (also a UNION ALL of a total and a per-dimension query) ran unchanged: the session log line `DATABRICKSDELTA_10000 [INFO] SQL QUERY:` shows exactly the text sent, and no wrapper view, table or staging object was created in Databricks. Declare the measure as a DOUBLE/FLOAT port (cast DECIMAL measures, see the Hyper limit when the target is Tableau). Reading the metric view as a plain object (SELECT *) does not evaluate measures, so use the custom query.

# Evidence

Test task read 3 rows (total + 2 channels) from the metric view and published them; values matched the warehouse's own answer (2026-10-21)[^evidence]

[^evidence]: Field evidence
