---
type: "IDMC Lesson"
title: "A Salesforce duplicate rule can silently block IDMC and CAI upserts"
description: "An active standard Contact duplicate rule blocked new Contacts from both a CAI real-time path and a batch CDI sync."
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-061"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-26"}]
stale_after: "2027-01-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce duplicate rule can silently block IDMC and CAI upserts

An active standard Contact duplicate rule blocked new Contacts from both a CAI real-time path and a batch CDI sync. Decide where deduplication lives (for example in the IDMC match step) and deactivate or adjust the Salesforce rule, then re-test both paths.

# Evidence

Records reached Salesforce after the rule was deactivated (2026-09-26)[^evidence]

[^evidence]: Field evidence
