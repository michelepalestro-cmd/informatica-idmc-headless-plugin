---
type: "IDMC Lesson"
title: "User password routes: POST /public/core/v3/Users/ChangePassword and /Users/ResetPassword"
description: "`POST /public/core/v3/Users/ChangePassword` with `{\"userId\":\"<id>\",\"oldPassword\":\"<old>\",\"newPassword\":\"<new>\"}` changes a password."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-110"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# User password routes: POST /public/core/v3/Users/ChangePassword and /Users/ResetPassword

`POST /public/core/v3/Users/ChangePassword` with `{"userId":"<id>","oldPassword":"<old>","newPassword":"<new>"}` changes a password. `POST /public/core/v3/Users/ResetPassword` with `{"userId":"<id>","securityAnswer":"<answer>","newPassword":"<new>"}` resets it with the security answer. Note the capital U in `Users`. Rotating a service user's password this way still needs every stored copy updated (see the lockout lessons).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
