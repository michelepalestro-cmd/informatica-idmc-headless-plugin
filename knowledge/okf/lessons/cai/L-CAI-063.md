---
type: "IDMC Lesson"
title: "'Foreign key external ID not found' means the parent record does not exist yet"
description: "A Salesforce upsert that links a child to its parent by external id fails with \"Foreign key external ID not found\" when the parent is missing."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-063"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 'Foreign key external ID not found' means the parent record does not exist yet

A Salesforce upsert that links a child to its parent by external id fails with "Foreign key external ID not found" when the parent is missing. A real-time relay should retry, because the parent may land a moment later. For reconciliation, re-send the child without the relationship so its own fields are right, let the parent-creating job run, then re-link.

# Evidence

reconciliation matched 47/47 and 126/126 child records (2026-09-28)[^evidence]

[^evidence]: Field evidence
