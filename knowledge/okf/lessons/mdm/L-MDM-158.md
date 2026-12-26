---
type: "IDMC Lesson"
title: "nullIndicator 2 = equal or missing, and a different value blocks the match"
description: "In an exact match rule, nullIndicator 0 and 1 both need the value on both sides; 2 also accepts a missing value on the stored record and still refuses a different one, which gives a never-join rule."
tags: ["mdm", "recipe"]
x-idmc-id: "L-MDM-158"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# nullIndicator 2 = equal or missing, and a different value blocks the match

In an exact match rule, nullIndicator 0 and 1 both need the value on both sides; 2 also accepts a missing value on the stored record and still refuses a different one, which gives a never-join rule. antiIndicator 1 means must differ.

# Evidence

Search Match probe of 6 settings (2026-12-25)[^evidence]

[^evidence]: Field evidence
