---
type: "IDMC Lesson"
title: "Re-importing a mapping under the same GUID renames the task's parameters but keeps the task's description"
description: "When a mapping is re-imported with OVERWRITE under its existing GUID and its transformations have new names, the mapping task re-derives its `parameters[]` from the new names (`$<NEW_NAME>$`) and keeps their connections…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-243"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Re-importing a mapping under the same GUID renames the task's parameters but keeps the task's description

When a mapping is re-imported with OVERWRITE under its existing GUID and its transformations have new names, the mapping task re-derives its `parameters[]` from the new names (`$<NEW_NAME>$`) and keeps their connections, objects and operations. Its pre- and post-processing commands are kept too. The task's `description` and `shortDescription` are not updated: Explore keeps showing the old text. To change them, GET `/api/v2/mttask/<id>`, drop orgId/createTime/updateTime/createdBy/updatedBy, set `description`, POST the body back to the same id, then read it back.

# Evidence

read-back of the task before and after an OVERWRITE redeploy and a v2 POST (2026-10-12)[^evidence]

[^evidence]: Field evidence
