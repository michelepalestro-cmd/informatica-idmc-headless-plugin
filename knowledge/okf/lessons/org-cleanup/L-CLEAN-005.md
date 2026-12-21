---
type: "IDMC Lesson"
title: "Delete a single repository object with FRS `BaseEntities`, not `Documents`"
description: "`DELETE https://<pod>.<domain>.informaticacloud.com/frs/api/v1/BaseEntities('<frsGuid>')` with `IDS-SESSION-ID` (the call the Explore UI makes) deletes DBMI tasks (undeploy first), CAI processes (unpublish first), taskf…"
tags: ["org-cleanup", "overturned"]
x-idmc-id: "L-CLEAN-005"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete a single repository object with FRS `BaseEntities`, not `Documents`

`DELETE https://<pod>.<domain>.informaticacloud.com/frs/api/v1/BaseEntities('<frsGuid>')` with `IDS-SESSION-ID` (the call the Explore UI makes) deletes DBMI tasks (undeploy first), CAI processes (unpublish first), taskflows and profiles, answering 204. `DELETE .../frs/api/v1/Documents('<id>')` gives 403. Supersedes [L-CLEAN-030](../org-cleanup/L-CLEAN-030.md), [L-CLEAN-033](../org-cleanup/L-CLEAN-033.md).

# Evidence

204 on DBMI tasks, CAI processes and profiles (2026-09-26 to 2026-09-29)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CLEAN-030](../org-cleanup/L-CLEAN-030.md)
* [L-CLEAN-033](../org-cleanup/L-CLEAN-033.md)
