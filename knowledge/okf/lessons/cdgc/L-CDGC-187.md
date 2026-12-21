---
type: "IDMC Lesson"
title: "Clone a catalog source: GET a working one, drop the read-only fields, change name and scope, multipart POST"
description: "GET `.../ccgf-catalog-source-management/api/v1/datasources/<id>`, remove id, createdBy, lastModifiedBy, createdTime, lastModifiedTime, seedVersion, clonedCatalogSourceId, modelVersion, isDeleted; set name, description,…"
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-187"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone a catalog source: GET a working one, drop the read-only fields, change name and scope, multipart POST

GET `.../ccgf-catalog-source-management/api/v1/datasources/<id>`, remove id, createdBy, lastModifiedBy, createdTime, lastModifiedTime, seedVersion, clonedCatalogSourceId, modelVersion, isDeleted; set name, description, custom=false, endOfLife=false; rewrite the 'Filter Value' options per capability (Metadata Extraction scope, Data Profiling scope, Lineage Discovery 'Catalog Source Name' list), then POST it as multipart part `dataSource` -> 201 with the new id. For a data-integration (IICS) source re-supply the IDMC login (IICS URL / User / Password options) in the same body: the GET carries the password encrypted. Start the scan with `POST /data360/executable/v1/catalogsource/<id>` {capabilityNames: [...]} and poll `/data360/observable/v1/jobs/<jobId>?expandChildren=TASK-HIERARCHY`. Scan the database source before the data-integration source so lineage can stitch onto it.

# Evidence

2 sources cloned (database with profiling scope, IICS with lineage filter): POST 201 x2, read-back scopes as set, scans ran[^evidence]

[^evidence]: Field evidence
