---
type: "IDMC Lesson"
title: "A catalog source update must repeat the id inside the JSON part"
description: "`PUT https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` (multipart, like the create) answers 400 'dataSource id in request path and body do not match' when the JSON om…"
tags: ["cdgc", "gotcha", "400"]
x-idmc-id: "L-CDGC-163"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-06"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A catalog source update must repeat the id inside the JSON part

`PUT https://cdgc-api.<domain>.informaticacloud.com/ccgf-catalog-source-management/api/v1/datasources/<id>` (multipart, like the create) answers 400 'dataSource id in request path and body do not match' when the JSON omits `id`. GET the definition, change it, set `id` to the path id, PUT it back and read it back.

# Evidence

400 without the id, 200 with it; the read-back showed the new connection binding[^evidence]

[^evidence]: Field evidence
