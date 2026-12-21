---
type: "IDMC Lesson"
title: "List projects and folders with created time and creator through FRS OData: /frs/api/v1/Projects, /Folders, /Projects('<id>')/Folders"
description: "`GET https://<pod>.<domain>.informaticacloud.com/frs/api/v1/Projects?$top=1000&$skip=<n>` (also `/frs/api/v1/Folders` and `/frs/api/v1/Projects('<projectId>')/Folders`) with header `IDS-SESSION-ID: <sessionId>` returns…"
tags: ["migration", "route"]
x-idmc-id: "L-MIG-106"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# List projects and folders with created time and creator through FRS OData: /frs/api/v1/Projects, /Folders, /Projects('<id>')/Folders

`GET https://<pod>.<domain>.informaticacloud.com/frs/api/v1/Projects?$top=1000&$skip=<n>` (also `/frs/api/v1/Folders` and `/frs/api/v1/Projects('<projectId>')/Folders`) with header `IDS-SESSION-ID: <sessionId>` returns `{"value":[{id,name,description,createdBy,lastUpdatedBy,createdTime,lastUpdatedTime,documentType,parentInfo:[{parentId,parentName,parentType}]}]}`; page until fewer than `$top` rows. `createdBy`/`lastUpdatedBy` are user ids (map them through `GET /public/core/v3/users`); a folder's project is the `parentInfo` entry with `parentType` Project. The v3 objects API has no created time or creator, so fall back to it only when FRS fails.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
