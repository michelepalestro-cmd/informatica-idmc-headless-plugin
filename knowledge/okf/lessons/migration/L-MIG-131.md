---
type: "IDMC Lesson"
title: "v3 objects q grammar: lowercase and/or only (AND gives 400 V3API_ObjectsListError_04); name and path are not filterable; offset/page are ignored"
description: "On `GET <baseApiUrl>/public/core/v3/objects`, `q=location==\"<project>/<folder>\" and type==\"MTT\"` works but the same with uppercase `AND` answers 400 V3API_ObjectsListError_04 'Query parse error'."
tags: ["migration", "gotcha", "400"]
x-idmc-id: "L-MIG-131"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 objects q grammar: lowercase and/or only (AND gives 400 V3API_ObjectsListError_04); name and path are not filterable; offset/page are ignored

On `GET <baseApiUrl>/public/core/v3/objects`, `q=location=="<project>/<folder>" and type=="MTT"` works but the same with uppercase `AND` answers 400 V3API_ObjectsListError_04 'Query parse error'. `name=="<x>"` and `path=="<x>"` answer 400 'Invalid query parameter', so an asset cannot be found by name server-side: filter by location and type, then match the last `path` segment (objects carry id, path, type, description, updatedBy, updateTime, tags, sourceControl, customAttributes, but no name or status). Page size caps at 200 whatever pageSize/limit says; `offset=` and `page=` are silently ignored (you get page one again), only `skip=` advances.

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
