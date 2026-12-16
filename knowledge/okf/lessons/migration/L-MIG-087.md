---
type: "IDMC Lesson"
title: "Make view-only walk-through copies of mappings with FRS CopyEntities: name and describe them in the call, omit conflictResolution ('NONE' gives XFER_500), and take the new id from tgtGuid"
description: "`POST https://<pod>.<domain>.informaticacloud.com/frs/api/v1/CopyEntities` (header `IDS-SESSION-ID`) with {\"xferSpec\": {\"targetLocationId\": \"<folderId>\", \"sourceSpecArr\": [{\"sourceEntityId\": \"<frsId>\", \"destName\": \"<new…"
tags: ["migration", "recipe", "XFER_200", "XFER_500"]
x-idmc-id: "L-MIG-087"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-02"}]
stale_after: "2027-03-02"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Make view-only walk-through copies of mappings with FRS CopyEntities: name and describe them in the call, omit conflictResolution ('NONE' gives XFER_500), and take the new id from tgtGuid

`POST https://<pod>.<domain>.informaticacloud.com/frs/api/v1/CopyEntities` (header `IDS-SESSION-ID`) with {"xferSpec": {"targetLocationId": "<folderId>", "sourceSpecArr": [{"sourceEntityId": "<frsId>", "destName": "<new name>", "destDesc": "<text>", "resetExpiryTime": false, "mergeTags": ""}]}}. It answers XFER_200, with resultValue FRS_2xx and the copy's id in value[].statusArr[].tgtGuid. Adding "conflictResolution": "NONE" fails with XFER_500 'Unknown conflict resolution policy', so leave the key out. To set or fix a description later, `PATCH .../frs/api/v1/Documents('<id>')` {"description"} and read it back (as for rule specifications, [L-DQ-094](../dq-profiling/L-DQ-094.md)). A copy is only the mapping, with no mapping task, so it adds nothing to lineage: an IICS source harvests a mapping only through an in-scope task ([L-CDGC-157](../cdgc/L-CDGC-157.md)). Put walk-through copies in a separate project outside the IICS catalog source's filter, and link the lineage of the live assets. Record each source's updateTime before the copy and compare it after, to prove the originals were not touched. Undo = `DELETE .../BaseEntities('<copyId>')` ([L-CLEAN-005](../org-cleanup/L-CLEAN-005.md)).

# Evidence

16 mappings copied into a new 4-folder project, each named and described in one call; updateTime unchanged on all 16 originals; the conflictResolution 'NONE' probe failed with XFER_500 (2026-11-02)[^evidence]

[^evidence]: Field evidence
