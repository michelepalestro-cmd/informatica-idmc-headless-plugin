---
type: "IDMC Lesson"
title: "Automate with a native IDMC user; SSO-only users and login-name mismatches fail native login"
description: "If a login keeps returning \"User name or password is not valid\", the IDMC login name may differ from the e-mail address, the password may be a placeholder, or the user may be SSO-federated with no IDMC-native password;…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-045"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Automate with a native IDMC user; SSO-only users and login-name mismatches fail native login

If a login keeps returning "User name or password is not valid", the IDMC login name may differ from the e-mail address, the password may be a placeholder, or the user may be SSO-federated with no IDMC-native password; native REST login then needs a native user or an API-only user. Confirm the exact login once in a browser before any scripted attempt, stop after the first failure, and run automation as a dedicated native automation user rather than a personal or SSO account.

# Evidence

One credential was rejected by the v2 login (403 UI_10000), the v3 login (400) and the identity Login (400); it was attributed to an SSO password, although the domain may also have been wrong (2026-08-18); a later case resolved by a reset (2026-09-28)[^evidence]

[^evidence]: Field evidence
