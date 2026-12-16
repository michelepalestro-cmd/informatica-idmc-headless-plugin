---
type: "IDMC Lesson"
title: "Sub-org membership is explicit per user and org switching is an admin action"
description: "If a login lands in a different org than the one you were asked to work in, stop: every documented org-switch path returned 404, so reaching another org is an admin action, not something to route around."
tags: ["auth", "gotcha", "403", "APP_13407", "REPO_10404"]
x-idmc-id: "L-AUTH-050"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Sub-org membership is explicit per user and org switching is an admin action

If a login lands in a different org than the one you were asked to work in, stop: every documented org-switch path returned 404, so reaching another org is an admin action, not something to route around. A parent-org admin could not read a child org's agents (`403 APP_13407`), and a sub-org user could not read `/api/v2/org/<id>` (`403 REPO_10404`).

# Evidence

Probes as a sub-org user and as the parent-org admin (2026-07-26)[^evidence]

[^evidence]: Field evidence
