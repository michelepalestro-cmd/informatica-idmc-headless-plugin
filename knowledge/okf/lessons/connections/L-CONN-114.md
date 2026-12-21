---
type: "IDMC Lesson"
title: "ContentVersion.FirstPublishLocationId is set on version 1 only: filtering on it misses every new version of a file"
description: "Salesforce fills `FirstPublishLocationId` (the record a file was first attached to) only on a file's first ContentVersion; every later version, uploaded with `ContentDocumentId`, has it null."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-114"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-13"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-13"}]
stale_after: "2027-02-10"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# ContentVersion.FirstPublishLocationId is set on version 1 only: filtering on it misses every new version of a file

Salesforce fills `FirstPublishLocationId` (the record a file was first attached to) only on a file's first ContentVersion; every later version, uploaded with `ContentDocumentId`, has it null. A source filter such as `FirstPublishLocationId IN ('<parentId>')` (or a semi-join on the parent object) therefore never reads a new version, and a pipeline that should react to an updated document silently keeps the old one. Filter on `ContentDocumentId IN ('<docId>',...)` instead (the same on every version), or find the documents first through `ContentDocumentLink` (`LinkedEntityId = '<parentId>'`), and carry the parent attributes from version 1 downstream (for example `MAX(<parent column>) OVER (PARTITION BY <document id>)` in a warehouse view).

# Evidence

SOQL read-back of four versions: version 1 had the parent id, versions 2 had null; the pipeline read no new version until the filter moved to ContentDocumentId, then decided on version 2 (2026-10-13)[^evidence]

[^evidence]: Field evidence
