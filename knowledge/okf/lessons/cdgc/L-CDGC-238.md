---
type: "IDMC Lesson"
title: "CDGC knowledge-query grammar for /data360/search/v1/assets"
description: "knowledgeQuery strings compose: `Data Elements related to Classification with Name 'Email' or 'Birth date'`, `..."
tags: ["cdgc", "fact"]
x-idmc-id: "L-CDGC-238"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CDGC knowledge-query grammar for /data360/search/v1/assets

knowledgeQuery strings compose: `Data Elements related to Classification with Name 'Email' or 'Birth date'`, `... with sensitivity in ( High, Medium )`, `... in resource "<Source>"`, `data elements in (resource "A" or "B")`, `Technical Data Sets ... with name *x*`, `Data Elements related to (business terms which are critical data element)`, `data elements related with curation status ACCEPTED|AUTO_ACCEPTED|REJECTED|NONE to data classification` (pending CLAIRE recommendations are NONE, not PENDING), `data quality rule occurrence ... with threshold result "not acceptable"`, `(...) dimension Validity`, `Modified on within last 7 days`, `<x> with Stakeholder @"<user>"`. Lineage: `(all in resource "A") related through core.DataSetDataFlow to (any in resource "B")`. A comma combines several types in one query.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
