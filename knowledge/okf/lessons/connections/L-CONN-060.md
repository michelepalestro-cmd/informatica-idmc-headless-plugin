---
type: "IDMC Lesson"
title: "The Salesforce connector drops SOAP 'long' fields on read"
description: "Reading Salesforce objects through the IDMC Salesforce connector dropped fields of SOAP type long, so count fields came back empty."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-060"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The Salesforce connector drops SOAP 'long' fields on read

Reading Salesforce objects through the IDMC Salesforce connector dropped fields of SOAP type long, so count fields came back empty. Fetch those fields with the Salesforce REST API in a helper and join them in the warehouse.

# Evidence

Counts populated only through REST (2026-09-26)[^evidence]

[^evidence]: Field evidence
