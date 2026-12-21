---
type: "IDMC Lesson"
title: "Keep Salesforce and other SaaS targets inside their API and storage limits"
description: "A small SaaS target (for example a Developer Edition org with a few MB of storage) fills quickly: count the API calls per lane (about 10 per activity-lane run and 18 per customer-lane run were seen, about 2,000 a day) a…"
tags: ["connections", "gotcha"]
x-idmc-id: "L-CONN-075"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-01"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-01"}]
stale_after: "2027-01-29"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Keep Salesforce and other SaaS targets inside their API and storage limits

A small SaaS target (for example a Developer Edition org with a few MB of storage) fills quickly: count the API calls per lane (about 10 per activity-lane run and 18 per customer-lane run were seen, about 2,000 a day) and cap child-object retention in the source query (a 60-day window still refilled a 5 MB org, while 7 days plus a daily retention job held, [L-CONN-088](../connections/L-CONN-088.md)), or writes start failing with storage errors that look like pipeline bugs.

# Evidence

Storage at 4 of 5 MB and ~2k API calls/day measured (2026-09-25/26); a 60-day window refilled the org and a 7-day window held (2026-10-01)[^evidence]

[^evidence]: Field evidence
