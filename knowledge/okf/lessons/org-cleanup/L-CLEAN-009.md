---
type: "IDMC Lesson"
title: "Delete users with `DELETE /public/core/v3/users/<id>` (204)"
description: "`DELETE https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/users/<userId>` (header `INFA-SESSION-ID`) returns 204."
tags: ["org-cleanup", "overturned"]
x-idmc-id: "L-CLEAN-009"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Delete users with `DELETE /public/core/v3/users/<id>` (204)

`DELETE https://<pod>.<domain>.informaticacloud.com/saas/public/core/v3/users/<userId>` (header `INFA-SESSION-ID`) returns 204. Back up `GET /public/core/v3/users` to JSON first, and keep the `CAI_Anonymous_<orgIdV3>` system user (anonymous `/active-bpel/public/rt` calls need it) and any service user a live process or catalog scanner signs in as (grep the hosts and configs first). In-place edit (PUT or PATCH) remains unproven, so an edit is delete plus re-create. Supersedes [L-CLEAN-029](../org-cleanup/L-CLEAN-029.md).

# Evidence

29 users deleted and read back (2026-09-28)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CLEAN-029](../org-cleanup/L-CLEAN-029.md)
