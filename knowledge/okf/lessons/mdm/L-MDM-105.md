---
type: "IDMC Lesson"
title: "C360 File Import CSV rules: <fieldGroupId>_fgid keys, country, DateTime format, never the Default source"
description: "Each field group used needs a Source Primary Key column named <fieldGroupInternalId>_fgid (e.g."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-105"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# C360 File Import CSV rules: <fieldGroupId>_fgid keys, country, DateTime format, never the Default source

Each field group used needs a Source Primary Key column named <fieldGroupInternalId>_fgid (e.g. address_fgid, X_BankAccount_fgid), unique within a record, not globally; a wrong name gives 'required fields not mapped'. Address requires country. A DateTime field needs 'yyyy-MM-dd HH:mm:ss' (append 00:00:00), a Date field accepts yyyy-MM-dd, and a date-pattern mismatch leaves the Import button greyed out with no error. Delete auto-mappings into unwanted field groups (Identifier, Tax Details), or their keys become required, and never import under the Default source system: those records cannot be edited afterwards.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code only); not probed here[^evidence]

[^evidence]: Field evidence
