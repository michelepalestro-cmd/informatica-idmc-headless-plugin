---
type: "IDMC Lesson"
title: "SCIM 2.0: manage SCIM tokens on v3 and read SCIM-managed users and groups on /scim-service"
description: "Prereqs: Administrator options 'Map SAML Groups and Roles' and 'Enable IdP to push users/groups using SCIM 2.0' on, and a role that can read and update the org."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-128"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SCIM 2.0: manage SCIM tokens on v3 and read SCIM-managed users and groups on /scim-service

Prereqs: Administrator options 'Map SAML Groups and Roles' and 'Enable IdP to push users/groups using SCIM 2.0' on, and a role that can read and update the org. `GET <baseApiUrl>/public/core/v3/scimTokens` lists {id, value (masked), expiry, status}; `POST .../scimTokens` (no body) returns a new token with its full value once; `DELETE .../scimTokens/<tokenId>` -> 204. At most two tokens may exist, expired ones included, so delete one before creating a third. Reads: `GET <serverUrl>/scim-service/Users?filter=userName eq "<user>"` and `GET <serverUrl>/scim-service/Groups`, headers `Content-Type: application/scim+json` and `Authorization: <SCIM token>` (no session header); paging startIndex (1-based), count, sortOrder asc|desc.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
