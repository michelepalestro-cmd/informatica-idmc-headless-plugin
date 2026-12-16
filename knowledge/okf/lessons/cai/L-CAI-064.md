---
type: "IDMC Lesson"
title: "A Salesforce duplicate rule can silently block Contact upserts from CAI and CDI alike"
description: "An active standard Contact duplicate rule blocked new Contacts from both the CAI real-time path and the CDI batch sync."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-064"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce duplicate rule can silently block Contact upserts from CAI and CDI alike

An active standard Contact duplicate rule blocked new Contacts from both the CAI real-time path and the CDI batch sync. Decide where deduplication lives (the IDMC match step, the CRM's own identity resolution), deactivate or adjust the CRM rule, and re-test both paths.

# Evidence

records reached Salesforce after the rule was deactivated (2026-09-26)[^evidence]

[^evidence]: Field evidence
