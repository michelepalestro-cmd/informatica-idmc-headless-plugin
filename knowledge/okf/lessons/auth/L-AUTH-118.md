---
type: "IDMC Lesson"
title: "Log in to IDMC with an identity-provider JWT: POST /ma/api/v2/user/loginOAuth"
description: "POST https://<login-host>/ma/api/v2/user/loginOAuth with {\"orgId\":\"<orgId>\",\"oauthToken\":\"<jwt>\"} exchanges a short-lived JWT from the org's identity provider (obtained by ROPC from Okta, Entra ID and the like) for a v2…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-118"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Log in to IDMC with an identity-provider JWT: POST /ma/api/v2/user/loginOAuth

POST https://<login-host>/ma/api/v2/user/loginOAuth with {"orgId":"<orgId>","oauthToken":"<jwt>"} exchanges a short-lived JWT from the org's identity provider (obtained by ROPC from Okta, Entra ID and the like) for a v2 session; the response has the v2 login shape (serverUrl, icSessionId). It needs SAML configured org-wide. A monitoring vendor's agent uses it as the non-password mode beside v2 /ma/api/v2/user/login and v3 /saas/public/core/v3/login.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
