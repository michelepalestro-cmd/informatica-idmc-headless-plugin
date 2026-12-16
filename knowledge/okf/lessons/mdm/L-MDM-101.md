---
type: "IDMC Lesson"
title: "MDM SaaS custom internal IDs get the org namespace prefix"
description: "Business 360 prepends the org namespace (for example X_) to every custom internal ID, so a field group created as BankAccount is stored as X_BankAccount."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-101"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM SaaS custom internal IDs get the org namespace prefix

Business 360 prepends the org namespace (for example X_) to every custom internal ID, so a field group created as BankAccount is stored as X_BankAccount. CDI mappings, File Import column names and API field maps must use the prefixed id.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
