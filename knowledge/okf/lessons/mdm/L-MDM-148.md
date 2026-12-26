---
type: "IDMC Lesson"
title: "Fields of an existing MDM SaaS entity can be added, lengthened, shortened and removed over the metadata API"
description: "PUT /metadata/api/v2/objects/businessEntity/<id> with the live _meta answered 204 for each change on an entity without real data."
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-148"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Fields of an existing MDM SaaS entity can be added, lengthened, shortened and removed over the metadata API

PUT /metadata/api/v2/objects/businessEntity/<id> with the live _meta answered 204 for each change on an entity without real data. So build the entity from a schema file and compare it line by line after every change.

# Evidence

live API answers, 2026-12-24[^evidence]

[^evidence]: Field evidence
