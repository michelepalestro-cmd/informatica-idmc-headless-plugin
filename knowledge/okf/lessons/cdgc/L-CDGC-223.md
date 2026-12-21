---
type: "IDMC Lesson"
title: "A Tableau catalog scan hangs in Test Connection, with no timeout, when an in-scope workbook reads from a warehouse that is gone: the stitching check opens that connection"
description: "Two scans of a Tableau catalog source sat with Test Connection RUNNING and extraction SUBMITTED, although the Tableau server answered fine; the first was cancelled after 74 minutes."
tags: ["cdgc", "gotcha", "406"]
x-idmc-id: "L-CDGC-223"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-26"}]
stale_after: "2027-02-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Tableau catalog scan hangs in Test Connection, with no timeout, when an in-scope workbook reads from a warehouse that is gone: the stitching check opens that connection

Two scans of a Tableau catalog source sat with Test Connection RUNNING and extraction SUBMITTED, although the Tableau server answered fine; the first was cancelled after 74 minutes. The scanner writes thread dumps every 10 minutes under `<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-*/jobs/<ts>-*/debug/thread_dumps/`. The stuck thread was `ConnectionsChecker.checkConnections -> DatabricksRepository.fetchDatabases -> getCurrentCatalogName -> Databricks JDBC Thrift GetOperationStatus`, waiting on an SSL socket read with no timeout. The source's project filter took in workbooks whose data sources read from a Databricks workspace that had been shut down, and the scanner checks those warehouse connections for lineage stitching. Until it is cancelled ([L-CDGC-221](../cdgc/L-CDGC-221.md)), the job blocks the next scan with 406 'Job is in progress'. To find the job id: `GET https://cdgc-api.<domain>.informaticacloud.com/ccgf-orchestration-management-api-server/api/v1/jobs?metadataOnly=false&offset=<n>&limit=60`. The list is oldest first, so start at total-60. Fix: give the Tableau projects you need their own catalog source whose stitching names only live warehouse sources, or drop the dead project from the filter. With Metadata Change Option = Delete, a narrowed filter purges every asset of the dropped project ([L-CDGC-028](../cdgc/L-CDGC-028.md)), so set Retain first or use a new source. Then re-run the reference MERGE ([L-CDGC-201](../cdgc/L-CDGC-201.md)).

# Evidence

two hung scans, one cancelled after 74 minutes; the stuck thread found in the 10-minute thread dumps (read-only on the agent); a dedicated Tableau source stitched to one live warehouse source then scanned, and both lineage links passed an automated order check (2026-10-26)[^evidence]

[^evidence]: Field evidence
