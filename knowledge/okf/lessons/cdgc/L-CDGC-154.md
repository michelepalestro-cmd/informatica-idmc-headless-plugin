---
type: "IDMC Lesson"
title: "A BigQuery catalog source scans only datasets its account can query in the connection's project: the scanner's metadata SQL runs as query jobs there"
description: "Metadata Extraction on a Google BigQuery catalog source lists datasets with `region-<location>`.INFORMATION_SCHEMA.SCHEMATA and reads each one through `<dataset>`.INFORMATION_SCHEMA.TABLES, COLUMNS and ROUTINES, never p…"
tags: ["cdgc", "wall"]
x-idmc-id: "L-CDGC-154"
x-idmc-kind: "WALL"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
status: "draft"
x-idmc-status: "disputed"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery catalog source scans only datasets its account can query in the connection's project: the scanner's metadata SQL runs as query jobs there

Metadata Extraction on a Google BigQuery catalog source lists datasets with `region-<location>`.INFORMATION_SCHEMA.SCHEMATA and reads each one through `<dataset>`.INFORMATION_SCHEMA.TABLES, COLUMNS and ROUTINES, never project-qualified, as query jobs in the connection's Project ID. A service account that holds only dataset-level READER on a dataset in another project therefore gets a green connection test (1-2 s) and an empty v2 browse ([L-CONN-016](../connections/L-CONN-016.md)), yet the scan FAILS at Catalog Source Extraction within about 40 s with 'Scan finished with abnormal exit status. Reason: No input was processed'. The cause is only in the agent's scanner logs (`<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-*/logs/*_Sync.log` and `debug-*.log`, [L-CDGC-041](../cdgc/L-CDGC-041.md)): `Access Denied: Project <p>: User does not have bigquery.jobs.create permission in project <p>` on `POST .../bigquery/v2/projects/<p>/queries`. Pointing the connection at the account's own project does not help: the unqualified SQL then reads that project, so a `<other-project>.<dataset>.*` include filter has nothing to match. Grant the account `roles/bigquery.jobUser` in the dataset's project, or keep the data in a project where it can run jobs. 'Query the data' needs a cataloged asset ([L-MCP-121](../claire-mcp/L-MCP-121.md)), so it is blocked the same way. Disputed (2026-10-04): only the first case was tested (the account could not create query jobs in the connection's project, and the scan failed). The cross-project case, a connection pointed at the account's own project with a `<other-project>.<dataset>.*` include filter, was not reached in tests: the filter was removed before the only scan in that form. The expectation that it fails rests on the scanner's SQL shape (unqualified INFORMATION_SCHEMA queries run in the job's project), so treat it as likely, not as a tested wall; the jobUser grant in the dataset's project is the route that is known to matter.

# Evidence

One failed scan with the 403 in its scanner log (2026-10-04); direct dry-runs as the same account: 403 jobs.create with the job in the dataset's project, 200 with the job in its own project, while datasets.list, tables.list and tabledata.list (no job) worked; four earlier scan logs of a working BigQuery source showed only project-unqualified INFORMATION_SCHEMA SQL; the cross-project case (connection on the account's own project with an include filter on another project's dataset) was never scanned[^evidence]

[^evidence]: Field evidence
