---
type: "IDMC Lesson"
title: "A 403 on invoke is the process's access list, not an org role"
description: "When an authenticated invoke returns 403 \"User not authorized\", the caller is not in the process's Allowed Users or Allowed Groups (users there also need the Run privilege)."
tags: ["cai", "gotcha", "403"]
x-idmc-id: "L-CAI-033"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-06"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-06"}]
stale_after: "2026-11-03"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 403 on invoke is the process's access list, not an org role

When an authenticated invoke returns 403 "User not authorized", the caller is not in the process's Allowed Users or Allowed Groups (users there also need the Run privilege). Granting broad org roles, including admin and migration roles, did not help. Set the access list in the designer (or with the untested `asset/v1/update`) and republish.

# Evidence

403 persisted after an org role grant (2026-07-06); access semantics per Design guide pp.200-202[^evidence]

[^evidence]: Field evidence
