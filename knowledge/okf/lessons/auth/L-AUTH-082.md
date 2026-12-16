---
type: "IDMC Lesson"
title: "Repeated IDS_085 at login means the account is locked or its password changed"
description: "A session read repeated `IDS_085` answers as a lockout or a rotated password."
tags: ["auth", "error", "IDS_085"]
x-idmc-id: "L-AUTH-082"
x-idmc-kind: "ERROR"
generated: {"by": "idmc-mp/kb", "at": "2026-09-22"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-22"}]
stale_after: "2027-01-20"
status: "deprecated"
superseded_by: "/lessons/auth/L-AUTH-035.md"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Repeated IDS_085 at login means the account is locked or its password changed

A session read repeated `IDS_085` answers as a lockout or a rotated password. The same day a login at the org's own domain returned 200: the credentials had been posted to the wrong domain. Was believed 2026-09-22 (part of one session); overturned by [L-AUTH-035](../auth/L-AUTH-035.md).

# Evidence

Overturned the same day by a 200 at the correct domain (2026-09-22)[^evidence]

[^evidence]: Field evidence
