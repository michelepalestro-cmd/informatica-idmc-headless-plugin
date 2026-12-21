---
type: "IDMC Lesson"
title: "SAML group and role mappings over REST: Orgs/<orgId>/SAMLConfig/{groupMappings,roleMappings} and add/removeSamlGroupMappings"
description: "`GET /public/core/v3/Orgs/<orgId>/SAMLConfig/groupMappings?limit=200&skip=0` and `.../SAMLConfig/roleMappings` list the SSO mappings."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-108"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SAML group and role mappings over REST: Orgs/<orgId>/SAMLConfig/{groupMappings,roleMappings} and add/removeSamlGroupMappings

`GET /public/core/v3/Orgs/<orgId>/SAMLConfig/groupMappings?limit=200&skip=0` and `.../SAMLConfig/roleMappings` list the SSO mappings. `PUT /public/core/v3/Orgs/<orgId>/addSamlGroupMappings` with `{"groupMappings":[{"roleName":"<IDMC role>","samlGroupName":["<IdP group>"]}],"reuseGroup":true}` adds mappings (204). `reuseGroup:false` creates a new IDMC group instead of reusing one with the same name as the SAML group. `PUT .../removeSamlGroupMappings` with `{"groupMappings":[...]}` removes them (204). `<orgId>` is `userInfo.orgId` from the v3 login. Vendor documentation bundled in another repository gives the body fields as plural arrays (`samlGroupNames`, `samlRoleNames`): [L-AUTH-129](../auth/L-AUTH-129.md), not probed here.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
