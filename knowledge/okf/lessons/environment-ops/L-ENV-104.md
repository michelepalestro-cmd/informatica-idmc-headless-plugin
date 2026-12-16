---
type: "IDMC Lesson"
title: "A container that runs as a non-root uid can read a root-owned bind-mounted drop folder but not rename files in it, so every file batch errors with 0 records"
description: "A file-drop ingest container running as uid 1500 read files from a root-owned bind-mounted directory fine, but its consume step (rename to `.done`) failed and errored the whole batch, so nothing landed while HTTP source…"
tags: ["environment-ops", "gotcha"]
x-idmc-id: "L-ENV-104"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-01"}]
stale_after: "2026-11-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A container that runs as a non-root uid can read a root-owned bind-mounted drop folder but not rename files in it, so every file batch errors with 0 records

A file-drop ingest container running as uid 1500 read files from a root-owned bind-mounted directory fine, but its consume step (rename to `.done`) failed and errored the whole batch, so nothing landed while HTTP sources kept working. `chown -R <uid>:<gid>` the drop directory (or mount it with the right owner). Separately, the first version moved the file to `.done` BEFORE inserting it, so a failed insert lost the file: always read, insert, verify, then move (and tolerate a file another consumer already moved). The same ordering applies to any file listener or flat-file landing in front of IDMC.

# Evidence

Batches of 0 records until the chown; one data-loss path removed (2026-07-31/08-01)[^evidence]

[^evidence]: Field evidence
