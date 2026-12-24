---
type: "IDMC Lesson"
title: "Delete an empty folder with DELETE /frs/v1/Folders('<id>'); the Documents entity set answers FRS_284"
description: "After moving every asset out of a folder, `DELETE https://<pod>.<domain>.informaticacloud.com/frs/v1/Folders('<folderId>')` with header `IDS-SESSION-ID: <v2 session>` answers 204 and the folder is gone from the v3 objec…"
tags: ["migration", "route", "400", "FRS_284"]
x-idmc-id: "L-MIG-133"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-16"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete an empty folder with DELETE /frs/v1/Folders('<id>'); the Documents entity set answers FRS_284

After moving every asset out of a folder, `DELETE https://<pod>.<domain>.informaticacloud.com/frs/v1/Folders('<folderId>')` with header `IDS-SESSION-ID: <v2 session>` answers 204 and the folder is gone from the v3 objects list. The same id sent to `/frs/v1/Documents('<id>')` answers 400 `FRS_284` 'invalid entity set Documents for the asset', and v3 `DELETE /public/core/v3/objects/<id>` did not delete it. List the folder's assets first (every type, including profiles, which cannot be moved: [L-DQ-029](../dq-profiling/L-DQ-029.md)) and delete only when it is empty.

# Evidence

Two empty folders deleted, 204 each, after the Documents form returned FRS_284 (one org)[^evidence]

[^evidence]: Field evidence
