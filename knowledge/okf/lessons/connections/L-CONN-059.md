---
type: "IDMC Lesson"
title: "Salesforce checkbox fields need integer 1/0"
description: "When writing a Salesforce checkbox (boolean) field through the IDMC Salesforce connector, send an integer 1 or 0; string or boolean-looking values did not set the field."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-059"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce checkbox fields need integer 1/0

When writing a Salesforce checkbox (boolean) field through the IDMC Salesforce connector, send an integer 1 or 0; string or boolean-looking values did not set the field.

# Evidence

645 of 646 records correct after the fix (2026-09-26)[^evidence]

[^evidence]: Field evidence
