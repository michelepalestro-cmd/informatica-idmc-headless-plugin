---
type: "IDMC Lesson"
title: "List and read catalog sources"
description: "`GET .../ccgf-catalog-source-management/api/v1/datasources?offset=0&limit=100` returns `datasources[]` (id, name, type and more) and `GET .../datasources/<id>` returns the full definition, which doubles as the before-st…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-017"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List and read catalog sources

`GET .../ccgf-catalog-source-management/api/v1/datasources?offset=0&limit=100` returns `datasources[]` (id, name, type and more) and `GET .../datasources/<id>` returns the full definition, which doubles as the before-state backup. The data360 form `GET https://idmc-api.<domain>.informaticacloud.com/data360/catalog-source-management/v1/catalogsources` also returned the sources with `totalElements` on the orgs tested.

# Evidence

totalElements=4 (2026-06-28); 15 existing sources listed (2026-09-24); 200 on a dm-us org (2026-09-28)[^evidence]

[^evidence]: Field evidence
