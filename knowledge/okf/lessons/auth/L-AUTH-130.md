---
type: "IDMC Lesson"
title: "Register an OIDC identity provider before loginOAuth; the JWT must carry iss, sub, aud, exp, nbf, iat, jti and is single-use"
description: "`POST <baseApiUrl>/public/core/v3/Orgs/<orgId>/IdentityProviders` body {type:\"OIDC\", endPoints:{issuer:<https URL>, keys:<https JWKS URL>} (each at most 255 chars, same scheme, issuer a prefix of keys), accountPolicy:{l…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-130"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Register an OIDC identity provider before loginOAuth; the JWT must carry iss, sub, aud, exp, nbf, iat, jti and is single-use

`POST <baseApiUrl>/public/core/v3/Orgs/<orgId>/IdentityProviders` body {type:"OIDC", endPoints:{issuer:<https URL>, keys:<https JWKS URL>} (each at most 255 chars, same scheme, issuer a prefix of keys), accountPolicy:{link:{tokenClaim (default sub), matchType (e.g. uid)}}, signingAlgorithm (default RS256)}; GET lists it, PUT/DELETE `.../IdentityProviders/<idpId>`. Then `POST https://<login-host>/ma/api/v2/user/loginOAuth` {oauthToken, orgId}. The access token is accepted once (jti/uti replay protection); iss must equal the registered issuer; aud maps to the org's SAML entity id (`api://<orgId>.<cloud>-<region>.informaticacloud.com` or `api://<cloud>-<region>.informaticacloud.com`). Users must be activated SAML users. Refines [L-AUTH-118](../auth/L-AUTH-118.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
