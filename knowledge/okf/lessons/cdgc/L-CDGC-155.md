---
type: "IDMC Lesson"
title: "A BigQuery Metadata Extraction bills hundreds of MiB even for a tiny dataset: budget the scans"
description: "A Google BigQuery catalog source runs its metadata SQL as query jobs in the connection's project (L-CDGC-154), and some of those queries read region-level views."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-155"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A BigQuery Metadata Extraction bills hundreds of MiB even for a tiny dataset: budget the scans

A Google BigQuery catalog source runs its metadata SQL as query jobs in the connection's project ([L-CDGC-154](../cdgc/L-CDGC-154.md)), and some of those queries read region-level views. One Metadata Extraction of a dataset with 1 table and 10 rows ran 11 INFORMATION_SCHEMA query jobs within 8 s and billed 362,807,296 bytes (346 MiB): `region-<location>`.INFORMATION_SCHEMA.TABLE_STORAGE alone billed 176 MiB and the region-level SCHEMATA query 20 MiB. Region-level views cover every dataset of the project in that location, so the bill most likely follows the project's metadata (here a project with many other datasets), not the size of the scanned dataset. Every scan and scheduled rescan pays it again: set a scan budget (for example a few scans a month on on-demand billing), avoid frequent rescan schedules on large projects, and after the first scan list the jobs the connection's service account ran (`bq ls -j`, or INFORMATION_SCHEMA.JOBS) and add up total_bytes_billed.

# Evidence

The warehouse job list for one scan of a 1-table, 10-row dataset: 11 INFORMATION_SCHEMA query jobs by the connection's service account within 8 s, 362,807,296 bytes billed; the data prompt's COUNT(*) on the same table billed 0 bytes (2026-10-04)[^evidence]

[^evidence]: Field evidence
