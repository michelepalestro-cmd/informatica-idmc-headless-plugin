---
type: "IDMC Lesson"
title: "A CAI 403 on invoke is a per-process access list; other role gaps have their own signatures"
description: "A 403 when invoking a published CAI process comes from that process's allowed users and groups (grant the Service Consumer role on the process); broad org roles, including the migration and admin roles, did not fix it."
tags: ["auth", "gotcha", "401", "403"]
x-idmc-id: "L-AUTH-069"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A CAI 403 on invoke is a per-process access list; other role gaps have their own signatures

A 403 when invoking a published CAI process comes from that process's allowed users and groups (grant the Service Consumer role on the process); broad org roles, including the migration and admin roles, did not fix it. Other signatures of a role gap rather than a missing route: the CAI scheduler answering 401 while process lists answer JSON; MDM search returning `403 Authorization Client Error`; a CDQ dictionary host returning 401 on one pod (also recorded as not mounted there).

# Evidence

403 persisted after a broad role grant (2026-07-06); CAI scheduler 401 beside JSON process lists (2026-07-26)[^evidence]

[^evidence]: Field evidence
