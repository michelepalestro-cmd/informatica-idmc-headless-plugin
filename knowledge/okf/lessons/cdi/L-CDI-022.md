---
type: "IDMC Lesson"
title: "Clone a template mapping task over v2: which fields to strip and which parameters to set"
description: "Drop `id, orgId, createTime, updateTime, createdBy, updatedBy, frsGuid`."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-022"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Clone a template mapping task over v2: which fields to strip and which parameters to set

Drop `id, orgId, createTime, updateTime, createdBy, updatedBy, frsGuid`. Set `name`, `description`, `shortDescription` and `sessionProperties={}`, and pop `id` in every `parameters[]` entry. `$Source$`: `sourceConnectionId`; `customQuery` (or pop it); `sourceObject = objectName =` `'DUMMY_Source'` or `'<schema>/TABLE/<t>'`; each `extendedObject.object`/`objects[]` entry gets `{name, label, dbSchema:""}`. `$Target$`: `targetObject = targetObjectLabel = newObjectName = objectName = objectLabel = '<dataset>/<table>'`, `tgtObjectAttributes={"parent":"<dataset>"}`, `runtimeAttrs={}`, `oprRuntimeAttrs={"writeMode":"Bulk","writeDisposition":"Write truncate"}`, `truncateTarget=false`. `POST /api/v2/mttask` and require 200.

# Evidence

159 tasks built this way; probe tasks created and deleted with zero residue[^evidence]

[^evidence]: Field evidence
