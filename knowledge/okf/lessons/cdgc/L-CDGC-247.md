---
type: "IDMC Lesson"
title: "certified:true covers datasets only: on terms, domains, policies or columns it returns silently empty"
description: "Certification is a Dataset-only flag, so a certified:true filter on BusinessTerm, Domain, Policy or Column searches returns zero because the filter excludes those classes, not because the tenant has a gap."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-247"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# certified:true covers datasets only: on terms, domains, policies or columns it returns silently empty

Certification is a Dataset-only flag, so a certified:true filter on BusinessTerm, Domain, Policy or Column searches returns zero because the filter excludes those classes, not because the tenant has a gap. Business assets carry trust in assetLifecycle (Published > Draft > Obsolete); filter them with assetLifecycle:['Published'], which works on every type. Never add certified:true to a glossary probe, and never pair certified:true with a bare query='*' for a topic search (arbitrary ranking, the wanted asset can fall off page one).

# Evidence

The vendor's own Claude plugin skill, read 2026-11-19; not probed here[^evidence]

[^evidence]: Field evidence
