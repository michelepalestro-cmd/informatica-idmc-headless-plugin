---
type: "IDMC Lesson"
title: "Salesforce fields that look empty may be hidden by field-level security"
description: "When fields written by IDMC look empty to a Salesforce user, check field-level security on that user's permission set before debugging the pipeline; the data may be there."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-062"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Salesforce fields that look empty may be hidden by field-level security

When fields written by IDMC look empty to a Salesforce user, check field-level security on that user's permission set before debugging the pipeline; the data may be there. The integration user also needs FLS on the fields it writes (for example lookup fields such as AccountId).

# Evidence

Data present once FLS was checked (2026-09-26)[^evidence]

[^evidence]: Field evidence
