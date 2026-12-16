---
type: "IDMC Lesson"
title: "Guard every CRM upsert: count gate, test-identity exclusion, retention window"
description: "Append to every CRM/SaaS upsert query: - **a count gate:** push nothing unless this cycle's count of valid golden records is at least 80% of what the target already holds, so a broken upstream load never overwrites good…"
tags: ["cdi", "process"]
x-idmc-id: "L-CDI-091"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Guard every CRM upsert: count gate, test-identity exclusion, retention window

Append to every CRM/SaaS upsert query: - **a count gate:** push nothing unless this cycle's count of valid golden records is at least 80% of what the target already holds, so a broken upstream load never overwrites good CRM data; - **a test-identity exclusion** that matches the BI layer's test filter; - **a retention window** for child objects when the target's storage is small. Filter test identities at the source query: deleting them in the target is pointless while scheduled upserts re-create them.

# Evidence

the batch sync stopped adding test rows; the target stayed within storage until real-time test traffic filled it[^evidence]

[^evidence]: Field evidence
