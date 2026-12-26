---
type: "IDMC Lesson"
title: "Read a connector's real field names headless, also for an MDM list"
description: "GET {serverUrl}/api/v2/connection/target/<v2 connection id>/fields?objectName=<path>&validateFields=false (header icSessionId) returns names, types and metaExtensions of every field; '/field/<name>' and the browse route…"
tags: ["mdm", "route"]
x-idmc-id: "L-MDM-154"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read a connector's real field names headless, also for an MDM list

GET {serverUrl}/api/v2/connection/target/<v2 connection id>/fields?objectName=<path>&validateFields=false (header icSessionId) returns names, types and metaExtensions of every field; '/field/<name>' and the browse routes do not. For a Business 360 FEP list object <entity>.<Group> the fields have plain names (eventYear) and only the parent link carries the group: <Group>_parentId (nativeName <Group>.parentId). parentId holds the root record's sourcePKey. Refines [L-CDI-017](../cdi/L-CDI-017.md). List the lists first with GET {mdm}/metadata/api/v1/objects/<entity>/flatSchema?flatAssetType=BusinessEntity; the bare group name answers 'Object(s) not found'.

# Evidence

2026-12-25: 300 + 450 list rows of 150 records loaded and read back right[^evidence]

[^evidence]: Field evidence
