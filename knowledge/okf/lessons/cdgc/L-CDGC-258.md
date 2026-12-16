---
type: "IDMC Lesson"
title: "CDGC bulk import over REST: multipart xlsx to data360/content/import/v1/assets, then poll the job"
description: "POST https://idmc-api.<domain>.informaticacloud.com/data360/content/import/v1/assets with Authorization: Bearer <jwt> and X-INFA-ORG-ID, multipart parts file (the .xlsx in the CDGC bulk-import template format) and confi…"
tags: ["cdgc", "route"]
x-idmc-id: "L-CDGC-258"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC bulk import over REST: multipart xlsx to data360/content/import/v1/assets, then poll the job

POST https://idmc-api.<domain>.informaticacloud.com/data360/content/import/v1/assets with Authorization: Bearer <jwt> and X-INFA-ORG-ID, multipart parts file (the .xlsx in the CDGC bulk-import template format) and config = {"validationPolicy":"CONTINUE_ON_ERROR_WARNING"} as application/json. The reply carries jobId; poll GET .../data360/observable/v1/jobs/<jobId> to COMPLETED, FAILED, COMPLETED_WITH_ERRORS or PARTIAL_COMPLETED, backing off on 429/502/503/504. One community kit creates Domains, Subdomains, Regulations, Policies, Legal Entities, Business Areas, Geographies, Systems, AI Systems, AI Models, Business Terms, Data Sets, DQ rule templates and relationships this way, one file per class in dependency order. The UI runs the same import in three steps, with a validation call first that works as a dry run. Refines [L-CDGC-051](../cdgc/L-CDGC-051.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
