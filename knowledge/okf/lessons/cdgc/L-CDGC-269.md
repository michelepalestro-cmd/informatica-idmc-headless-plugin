---
type: "IDMC Lesson"
title: "Custom lineage via a Custom catalog source: zip links.csv, stage it, create the source, run it"
description: "Build links.csv with header Source,Target,Association (reference ids, e.g."
tags: ["cdgc", "recipe"]
x-idmc-id: "L-CDGC-269"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Custom lineage via a Custom catalog source: zip links.csv, stage it, create the source, run it

Build links.csv with header Source,Target,Association (reference ids, e.g. core.ResourceParentChild from $resource), zip it, and POST it multipart to https://cdgc-api.<domain>.informaticacloud.com/ccgf-metadata-staging/api/v1/staging/files?serviceFunction=catalog-source-staging-producer, which returns filePath. Create (POST) or update (GET, edit, PUT) .../ccgf-catalog-source-management/api/v1/datasources with the multipart part dataSource: custom true, Custom OptionGroup with Metadata Source Type ['CSV Files'], Source Type ['Upload'], Propagate Empty Attributes ['True'], File Details [<fileName>, <filePath>]. Then run it with POST .../data360/executable/v1/catalogsource/<id>. List custom types with datasourceTypes?custom=true&offset=0&limit=10000. Refines [L-CDGC-236](../cdgc/L-CDGC-236.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
