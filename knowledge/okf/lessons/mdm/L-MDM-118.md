---
type: "IDMC Lesson"
title: "MDM Search filters: deleted records, incremental by _meta.lastUpdateDate range, exact phrases and system fields"
description: "Deleted masters: `{\"comparator\":\"IN\",\"fieldName\":\"recordStateIndicator\",\"fieldValue\":[\"DELETED\"]}` (or ACTIVE)."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-118"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM Search filters: deleted records, incremental by _meta.lastUpdateDate range, exact phrases and system fields

Deleted masters: `{"comparator":"IN","fieldName":"recordStateIndicator","fieldValue":["DELETED"]}` (or ACTIVE). Changed since: `{"comparator":"BETWEEN","fieldName":"_meta.lastUpdateDate","range":{"from":"<epoch ms>","to":"<epoch ms>"}}` (also `_meta.creationDate`, `_meta.createdBy`, `_meta.updatedBy`), which gives incremental extraction without Egress. An exact match is `"search":"\"London\""`; the words AND, OR and NOT as values must be quoted the same way or the call returns nothing; `NOT_EQUALS` skips blank fields (use IS_MISSING). Filter on `validationType` (ERROR, WARNING, INFO) or `validationState` (PASSED, FAILED); `searchLocale` is en or ja. Refines [L-MDM-091](../mdm/L-MDM-091.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
