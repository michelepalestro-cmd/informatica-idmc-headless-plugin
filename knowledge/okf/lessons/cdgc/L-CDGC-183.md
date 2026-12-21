---
type: "IDMC Lesson"
title: "An IICS catalog source's Database Ingestion filter needs Filter Conditions 'Database'"
description: "An IICS catalog source whose Metadata Filter Config has Filter Type CDIR with Filter Conditions 'All Types' ends Catalog Source Extraction PARTIAL_COMPLETED with 'Failed to extract CDIR inputs: Could not parse filter ex…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-183"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An IICS catalog source's Database Ingestion filter needs Filter Conditions 'Database'

An IICS catalog source whose Metadata Filter Config has Filter Type CDIR with Filter Conditions 'All Types' ends Catalog Source Extraction PARTIAL_COMPLETED with 'Failed to extract CDIR inputs: Could not parse filter expression: Include:All Types:<project>'. Filter Conditions 'Database' extracts the project's Database Ingestion and Replication tasks (class DatabaseIngestionAndReplicationTask). CDGC derived no lineage edges for those CDC tasks (their task instances came out empty), so add the source-to-target hop as curated lineage ([L-CDGC-179](../cdgc/L-CDGC-179.md)).

# Evidence

scan PARTIAL_COMPLETED with 'All Types'; COMPLETED with 'Database', 2 CDC task assets cataloged, 0 lineage hops (2026-10-08)[^evidence]

[^evidence]: Field evidence
