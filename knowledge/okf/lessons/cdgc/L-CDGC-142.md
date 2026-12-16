---
type: "IDMC Lesson"
title: "A Salesforce catalog source on the native Salesforce connection type does scan"
description: "The same Salesforce catalog source, bound to the same native `Salesforce` connection by its v2 id, scanned (Metadata Extraction: test connection COMPLETED, extraction PARTIAL_COMPLETED, ingestion COMPLETED) and cataloge…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-142"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce catalog source on the native Salesforce connection type does scan

The same Salesforce catalog source, bound to the same native `Salesforce` connection by its v2 id, scanned (Metadata Extraction: test connection COMPLETED, extraction PARTIAL_COMPLETED, ingestion COMPLETED) and cataloged every standard and custom object (`*__c`) with their fields. The earlier 'no permissions to access connections which are selected' refusal was therefore not a connection-type wall; its cause was not isolated (candidates: the metadata services were not selected on the runtime environment, or a connection permission since granted). Retry the scan with the metadata services selected before building a new connection.

# Evidence

Scan job ingested ~650 objects incl. custom objects (2026-09-30); refusal of 2026-09-29 on the same source[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-031](../cdgc/L-CDGC-031.md)
