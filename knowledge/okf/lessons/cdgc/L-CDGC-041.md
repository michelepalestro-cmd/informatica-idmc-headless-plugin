---
type: "IDMC Lesson"
title: "Verify a scan from the agent's scanner Sync log"
description: "When status APIs are unclear, read `<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-<uuid>/logs/<jobId>_Sync.log`."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-041"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-06-27"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Verify a scan from the agent's scanner Sync log

When status APIs are unclear, read `<agent_home>/apps/Metadata_Foundation_Agent/data/workspaces/<source>-<uuid>/logs/<jobId>_Sync.log`. Success markers: `Metadata extraction application completed`, `ProcessEnd status:Success`, counters with `failed:0`, `BULK_CONTENT_PUBLISHER "Writing N records"`, and a `BulkIngestionResponse` ingestionTaskId with Success. Confirm no scanner processes remain before calling a job stuck. A literal "not found" in these logs can be text inside a cataloged function body (e.g. a `RAISE EXCEPTION`), not an error.

# Evidence

Sync-log markers proved four sources published (411 tables, 3,620 columns, 481 FKs)[^evidence]

[^evidence]: Field evidence
