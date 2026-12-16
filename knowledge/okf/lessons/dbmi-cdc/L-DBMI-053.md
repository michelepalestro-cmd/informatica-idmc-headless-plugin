---
type: "IDMC Lesson"
title: "Keep the Simba BigQuery jar set that is proven for DBMI: a newer download broke the GCS staging writer on larger tables"
description: "On a new agent, a freshly downloaded Simba BigQuery JDBC set (1.8.1.x, 74 jars) let the driver load, but a DBMI initial load to BigQuery then ended `warning`: the small tables landed while every larger table failed in t…"
tags: ["dbmi-cdc", "gotcha"]
x-idmc-id: "L-DBMI-053"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep the Simba BigQuery jar set that is proven for DBMI: a newer download broke the GCS staging writer on larger tables

On a new agent, a freshly downloaded Simba BigQuery JDBC set (1.8.1.x, 74 jars) let the driver load, but a DBMI initial load to BigQuery then ended `warning`: the small tables landed while every larger table failed in the GCS staging writer with 'Broken pipe', 'Failed while waiting to get the write lock' and `NoSuchFileException` on a `W-TMP` file. The cloud-storage client jars bundled in that set are the likely cause. Copy the jar set from an agent where DBMI to BigQuery is proven ([L-DBMI-033](../dbmi-cdc/L-DBMI-033.md)) instead of mixing in a newer vendor download, restart the agent, and judge any driver change by an initial load of your largest table, not a small one.

# Evidence

An initial-load job ended 'warning': 3 small tables loaded and 5 larger ones failed in the GCS file writer after a freshly downloaded 1.8.1 jar set (74 jars) was installed on a new agent; the set proven on another agent is the remedy, its rerun on that agent is not recorded (2026-10-03)[^evidence]

[^evidence]: Field evidence
