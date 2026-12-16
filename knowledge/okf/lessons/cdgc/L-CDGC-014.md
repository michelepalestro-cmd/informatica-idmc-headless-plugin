---
type: "IDMC Lesson"
title: "Create a catalog source: multipart part dataSource on ccgf-catalog-source-management"
description: "`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources` (no trailing slash: a trailing slash gives 404) as `multipart/form-data` with exactly one part named `dataSource` (…"
tags: ["cdgc", "overturned", "500"]
x-idmc-id: "L-CDGC-014"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create a catalog source: multipart part dataSource on ccgf-catalog-source-management

`POST https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources` (no trailing slash: a trailing slash gives 404) as `multipart/form-data` with exactly one part named `dataSource` (`Content-Type: application/json`) holding the definition. Headers: Bearer JWT, `X-INFA-ORG-ID` and `IDS-SESSION-ID` (without `IDS-SESSION-ID` the runtime-environment validation fails). A plain JSON body returns 415; a definition without `custom` and `endOfLife` returns 500 "Custom flag cannot be null". Success returns the source with its new `id`; read it back with `GET .../datasources/<id>`. No MCC step is needed to register a source.

# Evidence

415, then 500, then success; 5 sources created and verified by GET in one dm-us org (2026-09-28/29), 3 in a dmp-us org (2026-09-24/25)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-128](../cdgc/L-CDGC-128.md)
