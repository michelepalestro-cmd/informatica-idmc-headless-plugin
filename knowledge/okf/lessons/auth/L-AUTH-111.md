---
type: "IDMC Lesson"
title: "v3 user create accepts forcePasswordChange, maxLoginAttempts, authentication (0 native, 1 SAML), aliasName, roles and groups"
description: "`POST /public/core/v3/users` takes `name`, `firstName`, `lastName` and `email`, plus optional `password` (empty: the user gets an activation email; at most 255 characters), `description`, `title`, `phone`, `forcePasswor…"
tags: ["auth", "fact"]
x-idmc-id: "L-AUTH-111"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 user create accepts forcePasswordChange, maxLoginAttempts, authentication (0 native, 1 SAML), aliasName, roles and groups

`POST /public/core/v3/users` takes `name`, `firstName`, `lastName` and `email`, plus optional `password` (empty: the user gets an activation email; at most 255 characters), `description`, `title`, `phone`, `forcePasswordChange`, `maxLoginAttempts`, `authentication` (0 native, 1 SAML), `aliasName`, `roles` (role ids) and `groups` (group ids). Set `maxLoginAttempts` on service users when you create them, rather than finding a low default later. Refines [L-AUTH-095](../auth/L-AUTH-095.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
