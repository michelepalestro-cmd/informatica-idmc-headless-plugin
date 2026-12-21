---
type: "IDMC Lesson"
title: "A Salesforce catalog scan by an API-only integration user ends PARTIAL_COMPLETED: the Tooling API refuses CustomObject, CustomField, ApexTrigger"
description: "Every Salesforce scan through a connection whose user has an API-only minimum-access profile ended PARTIAL_COMPLETED with all objects flagged, because the Tooling API answered INVALID_TYPE \"sObject type 'CustomObject' /…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-219"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce catalog scan by an API-only integration user ends PARTIAL_COMPLETED: the Tooling API refuses CustomObject, CustomField, ApexTrigger

Every Salesforce scan through a connection whose user has an API-only minimum-access profile ended PARTIAL_COMPLETED with all objects flagged, because the Tooling API answered INVALID_TYPE "sObject type 'CustomObject' / 'CustomField' / 'ApexTrigger' is not supported" for that user. Objects and fields were still ingested and lineage worked. Either give the scan user metadata-read permissions so the Tooling API objects are visible (not verified), or accept PARTIAL as benign after checking that ingestion COMPLETED. Refines [L-CDGC-142](../cdgc/L-CDGC-142.md).

# Evidence

Same PARTIAL on every Salesforce scan from two agent hosts; Test Connection and ingestion COMPLETED (2026-10-16 to 2026-10-19)[^evidence]

[^evidence]: Field evidence
