---
type: "IDMC Lesson"
title: "Create custom data-element classifications and lookup tables on ccgf-metadata-discovery"
description: "With the Bearer JWT and X-INFA-PRODUCT-ID: MCC on cdgc-api: GET /ccgf-metadata-discovery/api/v1/classifications?classificationType=DATA_ELEMENT&pageSize=2000 lists them, POST /classifications with a JSON definition crea…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-272"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create custom data-element classifications and lookup tables on ccgf-metadata-discovery

With the Bearer JWT and X-INFA-PRODUCT-ID: MCC on cdgc-api: GET /ccgf-metadata-discovery/api/v1/classifications?classificationType=DATA_ELEMENT&pageSize=2000 lists them, POST /classifications with a JSON definition creates one, and DELETE /classifications/<id> starts a deletion job. Lookup tables: GET /lookuptables?pageSize=500&pageNumber=0&sortBy=name&sortOrder=asc (origin OOTB marks built-ins), POST /lookuptables/import (multipart file CSV, name, description), PUT /lookuptables/<id>/import to replace, DELETE /lookuptables/<id>. Imports return lastJobId, polled on /ccgf-orchestration-management-api-server/api/v1/jobs/<id>. This gives a classification library to an org that has none. Refines [L-CDGC-204](../cdgc/L-CDGC-204.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
