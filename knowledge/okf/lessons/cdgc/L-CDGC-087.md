---
type: "IDMC Lesson"
title: "Database scans derive lineage only from view SQL (and CDI mappings through an IICS source)"
description: "A database scan derives data-flow lineage from a view's SQL, not from base tables: a table materialized by a CDI mapping gets only containment from the database scan (its logic lives in the mapping, visible only through…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-087"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-20"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Database scans derive lineage only from view SQL (and CDI mappings through an IICS source)

A database scan derives data-flow lineage from a view's SQL, not from base tables: a table materialized by a CDI mapping gets only containment from the database scan (its logic lives in the mapping, visible only through an IICS source). A view's lineage appears only when the view is inside the Metadata Extraction include scope, Lineage Discovery is enabled and the source is rescanned; Metadata Extraction alone did not even catalog a newly added view (0 nodes right after a successful scan). Keep a record that must show fan-in lineage as a view or a mapping target. Relationship Discovery (similar columns and join keys, containment-score threshold of 0.4 or more) is not lineage.

# Evidence

0 nodes and 0 edges after a Metadata-Extraction-only scan; an existing view's upstream edges derived automatically[^evidence]

[^evidence]: Field evidence
