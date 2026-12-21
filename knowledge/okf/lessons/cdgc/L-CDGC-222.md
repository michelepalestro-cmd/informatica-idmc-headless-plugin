---
type: "IDMC Lesson"
title: "IICS lineage to BigQuery: MERGE the connection reference onto the BigQuery source's Database root (the project)"
description: "Find the IICS source's reference `<iicsSourceId>_<CONN>://<CONN>~core.DataSource` (class core.DataSource, core.reference true), then `POST .../ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=MERGE` w…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-222"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-28"}]
stale_after: "2027-02-25"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# IICS lineage to BigQuery: MERGE the connection reference onto the BigQuery source's Database root (the project)

Find the IICS source's reference `<iicsSourceId>_<CONN>://<CONN>~core.DataSource` (class core.DataSource, core.reference true), then `POST .../ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=MERGE` with targetRootAsset `{"externalId": "<bqSourceId>://<gcpProject>~com.infa.odin.models.relational.Database", "origin": "<bqSourceId>", "isCaseSensitive": false, "location": "<bqSourceId>://<bqSourceId>/<gcpProject>"}`: the BigQuery project is the Database root. The job took about 4 minutes; prove it with a lineage walk.

# Evidence

Lineage Discovery COMPLETED with no ConnectionAssignmentRecommendation and the connection reference unresolved; after one MERGE the upstream walk from a gold table went from 0 to 52 edges, file -> raw -> mapping tasks -> silver -> gold, without a rescan (2026-10-28)[^evidence]

[^evidence]: Field evidence
