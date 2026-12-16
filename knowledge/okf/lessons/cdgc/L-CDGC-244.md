---
type: "IDMC Lesson"
title: "CDGC internal model, classification and workflow-definition routes"
description: "On cdgc-api: `GET /ccgf-metadata-discovery/api/v1/models` lists asset models and classTypes (Bearer, `x-infa-product-id: CDGC`, `Cookie: USER_SESSION=<sid>`)."
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-244"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC internal model, classification and workflow-definition routes

On cdgc-api: `GET /ccgf-metadata-discovery/api/v1/models` lists asset models and classTypes (Bearer, `x-infa-product-id: CDGC`, `Cookie: USER_SESSION=<sid>`). `GET /ccgf-metadata-discovery/api/v1/classifications?pageSize=100&pageNumber=0&sortBy=name&sortOrder=asc` and `/classifications/<id>` use the headers Bearer, IDS-SESSION-ID and `X-INFA-PRODUCT-ID: MCC`. Governance workflows: `GET /htm-carbon/api/v1/workflow-definitions?application=CDGC&isTemplate=true&sortByField=NAME&sort=ASC&offset=0&limit=50&search=` and `/workflow-definitions/<id>?idType=DEFINITION` (Bearer plus IDS-SESSION-ID).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
