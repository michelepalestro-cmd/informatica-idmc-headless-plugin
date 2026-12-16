---
type: "IDMC Lesson"
title: "v2 DELETE routes and how to read them back"
description: "With `icSessionId` on the v2 `serverUrl`, `DELETE /api/v2/{mttask|mapping|connection|agent|runtimeEnvironment|schedule|workflow}/<id>` returns 200."
tags: ["org-cleanup", "overturned", "403", "404"]
x-idmc-id: "L-CLEAN-006"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v2 DELETE routes and how to read them back

With `icSessionId` on the v2 `serverUrl`, `DELETE /api/v2/{mttask|mapping|connection|agent|runtimeEnvironment|schedule|workflow}/<id>` returns 200. A read-back 403 means gone; a deleted schedule's GET returns an empty 200 shell, so check the `GET /api/v2/schedule` list instead. Resolve a task's v2 id from its v3 id through `frsGuid` and a mapping's through `assetFrsGuid`; a mapping deletes only when its `tasks[]` is empty. `/api/v2/dtemplate/<id>` is a wrong path (404 HTML), and `DELETE /public/core/v3/objects/<id>` returned 404. Supersedes [L-CLEAN-028](../org-cleanup/L-CLEAN-028.md).

# Evidence

200 per delete with counts falling (mappings 123 to 61, 2026-08-20); read-backs across a full org cleanup (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CLEAN-028](../org-cleanup/L-CLEAN-028.md)
