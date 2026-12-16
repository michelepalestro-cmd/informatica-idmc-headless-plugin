---
type: "IDMC Lesson"
title: "MDM Search traps: same-entry matching in field groups, a 10-minute privilege lag, and index limits per record"
description: "Several conditions on one field group match only when a single entry satisfies all of them (city of one address plus street of another returns nothing)."
tags: ["mdm", "gotcha"]
x-idmc-id: "L-MDM-119"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM Search traps: same-entry matching in field groups, a 10-minute privilege lag, and index limits per record

Several conditions on one field group match only when a single entry satisfies all of them (city of one address plus street of another returns nothing). After changing record or field privileges or data access rules, custom-role users get wrong search results for at least 10 minutes. The search index job indexes at most 100 dynamic fields and 25,000 field-group entries per record (validation errors are indexed first), and flags overflow in `_indexValidationError.code` with `INDEX.100001` (dynamic fields) or `INDEX.100002` (entries); filter on that code to find records whose data is not fully searchable.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
