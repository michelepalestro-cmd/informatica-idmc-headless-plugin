---
type: "IDMC Lesson"
title: "Create business terms headless with data360/content/v1/assets"
description: "Same route and headers as a domain, with `{\"core.classType\":\"com.infa.ccgf.models.governance.BusinessTerm\",\"summary\":{\"core.name\":\"<name>\",\"core.description\":\"<definition>\"},\"parent\":{\"core.identity\":\"<domainIdentity>\"}…"
tags: ["cdgc", "overturned"]
x-idmc-id: "L-CDGC-051"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Create business terms headless with data360/content/v1/assets

Same route and headers as a domain, with `{"core.classType":"com.infa.ccgf.models.governance.BusinessTerm","summary":{"core.name":"<name>","core.description":"<definition>"},"parent":{"core.identity":"<domainIdentity>"}}`. Terms land in lifecycle Published with externalId `BT-<n>`; a term without `parent` was also accepted (2026-09-24). The term Hierarchy (term > subdomain > domain) resolves from the parent (reads show `__meta.parentLocation`), so no extra write is needed for it. The old `glossary/v1/terms` and `businessTerms` paths stay 404.

# Evidence

6 terms (2026-09-24); 33 terms in each of two orgs (2026-09-28/29), all Published[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-CDGC-125](../cdgc/L-CDGC-125.md)
