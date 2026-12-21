---
type: "IDMC Lesson"
title: "SAML mapping bodies use plural arrays samlGroupNames / samlRoleNames; role mappings have their own add/remove routes"
description: "Vendor docs give `PUT /public/core/v3/Orgs/<orgId>/addSamlGroupMappings` body {\"groupMappings\":[{\"roleName\":\"<role>\",\"samlGroupNames\":[\"<g1>\",\"<g2>\"]}],\"reuseGroup\":false} (plural `samlGroupNames`, not `samlGroupName`)."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-129"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SAML mapping bodies use plural arrays samlGroupNames / samlRoleNames; role mappings have their own add/remove routes

Vendor docs give `PUT /public/core/v3/Orgs/<orgId>/addSamlGroupMappings` body {"groupMappings":[{"roleName":"<role>","samlGroupNames":["<g1>","<g2>"]}],"reuseGroup":false} (plural `samlGroupNames`, not `samlGroupName`). SAML role mappings: `PUT .../addSamlRoleMappings` and `.../removeSamlRoleMappings` with {"roleMappings":[{"roleName","samlRoleNames":[...]}]}; group removal is `.../removeSamlGroupMappings` (one table in the doc says removeGroupMappings; the example uses removeSamlGroupMappings). All answer 204. GET `.../SAMLConfig/groupMappings` filters with q=roleId==|roleName==|samlGroupNames==, limit default 200, skip. Conflicts with [L-AUTH-108](../auth/L-AUTH-108.md): probe before relying on either.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
