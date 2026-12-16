---
type: "IDMC Lesson"
title: "loginSaml and loginSf: v2 logins with an IdP SAML assertion or a Salesforce session"
description: "`POST https://<login-host>/ma/api/v2/user/loginSaml` {samlToken:<Base64 SAML assertion XML>, orgId} returns the v2 user object (serverUrl, icSessionId)."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-131"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# loginSaml and loginSf: v2 logins with an IdP SAML assertion or a Salesforce session

`POST https://<login-host>/ma/api/v2/user/loginSaml` {samlToken:<Base64 SAML assertion XML>, orgId} returns the v2 user object (serverUrl, icSessionId). A SAML assertion already used for browser SSO is rejected for API login even if unexpired. `POST https://<login-host>/ma/api/v2/user/loginSf` takes a Salesforce session id and server URL obtained from the Salesforce Web Services API; the IDMC user must already be activated. Legacy orgs may have 6-character org ids instead of 22.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
