---
type: "IDMC Lesson"
title: "MDM Search hits are not records: prefixed field names, missing fields, Name-only lookups"
description: "Search hit fields are prefixed with the entity id without dots (`c360person.firstName`, `c360person.PostalAddress.addressLine1` for a nested group), while the business-entity read API uses unprefixed names; filter and s…"
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-120"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM Search hits are not records: prefixed field names, missing fields, Name-only lookups

Search hit fields are prefixed with the entity id without dots (`c360person.firstName`, `c360person.PostalAddress.addressLine1` for a nested group), while the business-entity read API uses unprefixed names; filter and sort fields take the prefixed form. Hits often lack fields the record has (fullName, birthDate, phone, e-mail), so read the full record with `GET .../entity/<be>/<businessId>` before acting. Lookups come as `{Code, Name}` but a hit may carry only Name; dates may come as epoch ms; the record key is `_meta.businessId`, never `_meta.id`.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
