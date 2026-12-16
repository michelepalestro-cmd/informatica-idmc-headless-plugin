---
type: "IDMC Lesson"
title: "Catalog source payload changes in 2026: Runtime Environment mandatory, JSON create answers 415"
description: "A maintained script records that from March 2026 the Execution > Runtime Settings option 'Runtime Environment' must be set (['MultiTenantServerless'] for a custom source); an empty value gives 500."
tags: ["cdgc", "gotcha", "415"]
x-idmc-id: "L-CDGC-270"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog source payload changes in 2026: Runtime Environment mandatory, JSON create answers 415

A maintained script records that from March 2026 the Execution > Runtime Settings option 'Runtime Environment' must be set (['MultiTenantServerless'] for a custom source); an empty value gives 500. From May 2026 a JSON-body create gives 415 Unsupported Media Type, and the datasource must go as the multipart part dataSource (filename blob, application/json). The 'Execution Mode' capability option and 'Metadata Schedule Settings' block were dropped from the payload. Refines [L-CDGC-014](../cdgc/L-CDGC-014.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
