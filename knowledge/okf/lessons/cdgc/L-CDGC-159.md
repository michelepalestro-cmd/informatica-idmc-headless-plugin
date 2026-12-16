---
type: "IDMC Lesson"
title: "Column-level CDI lineage headless: connectionAssignment with operationType=MERGE stitches IICS references (SPLIT undoes; ASSIGN is not a value)"
description: "Catalog the physical systems (Metadata Extraction, plus profiling and classification as needed) and an IICS source over the project's Data Integration assets with Lineage Discovery (L-CDGC-029)."
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-159"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Column-level CDI lineage headless: connectionAssignment with operationType=MERGE stitches IICS references (SPLIT undoes; ASSIGN is not a value)

Catalog the physical systems (Metadata Extraction, plus profiling and classification as needed) and an IICS source over the project's Data Integration assets with Lineage Discovery ([L-CDGC-029](../cdgc/L-CDGC-029.md)). Then stitch each connection reference of the IICS source to its physical catalog source: `POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-contentv2/api/v1/assignment/connectionAssignment?operationType=MERGE` with the identity headers and `{"sourceRootAsset": {"externalId": "<iicsSourceId>_<CONN>://<CONN>~core.DataSource", "origin": "<iicsSourceId>", "location": "<iicsSourceId>://<iicsSourceId>/<iicsSourceId>_<CONN>/<CONN>"}, "targetRootAsset": [{"externalId": "<sourceId>://<DATABASE>~com.infa.odin.models.relational.Database", "origin": "<sourceId>", "isCaseSensitive": false, "location": "<sourceId>://<sourceId>/<DATABASE>"}], "initialAssignment": true, "modifyAssignment": false}` returns a job id; the same body with `operationType=SPLIT` undoes it. `ASSIGN`, `UNASSIGN`, `ACCEPT` and `CREATE` fail the enum conversion: the accepted values are the catalog UI's `Merge` and `Split`. The job also completes for a reference that does not exist, so prove the stitch by reading a target table's lineage (hops through the mapping task); it showed without another scan. In a new org the Lineage Discovery auto-accept ([L-CDGC-140](../cdgc/L-CDGC-140.md)) had left these references unresolved.

# Evidence

ASSIGN, UNASSIGN, ACCEPT and CREATE rejected by enum conversion; MERGE job completed and a target table's lineage showed the mapping task with its sources and lookups; a bogus-twin reference also 'completed'[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-086](../cdgc/L-CDGC-086.md)
