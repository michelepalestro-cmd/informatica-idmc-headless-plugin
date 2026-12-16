---
type: "IDMC Lesson"
title: "DELETE on a catalog source purges its metadata but keeps the definition; update it with a multipart PUT that carries its id"
description: "`DELETE .../ccgf-catalog-source-management/api/v1/datasources/<id>` answers 200 with a datasourceDeleteJobResponse whose only task is 'Metadata Bulk Purge'; the job COMPLETES and the catalog source definition is still l…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-202"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-16"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-16"}]
stale_after: "2027-02-13"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# DELETE on a catalog source purges its metadata but keeps the definition; update it with a multipart PUT that carries its id

`DELETE .../ccgf-catalog-source-management/api/v1/datasources/<id>` answers 200 with a datasourceDeleteJobResponse whose only task is 'Metadata Bulk Purge'; the job COMPLETES and the catalog source definition is still listed afterwards (same id, isDeleted false). To change its filters, send `PUT .../datasources/<id>` as multipart part `dataSource` with the full definition INCLUDING `id`: 200 'datasource <name> updated successfully', and a read-back shows the new Filter Values.

# Evidence

source still listed 8 min after the purge job COMPLETED; PUT with id updated the filters (2026-10-16)[^evidence]

[^evidence]: Field evidence
