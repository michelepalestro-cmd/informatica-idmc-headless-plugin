---
type: "IDMC Lesson"
title: "Anti-pattern: reading SaaS record Ids back before child upserts builds a long serial chain"
description: "Upserting parents, reading their record Ids back into the warehouse (SObject → `sf_ids_<object>`, Write truncate) and joining them into child upserts makes a chain that must run strictly in order."
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-118"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Anti-pattern: reading SaaS record Ids back before child upserts builds a long serial chain

Upserting parents, reading their record Ids back into the warehouse (SObject → `sf_ids_<object>`, Write truncate) and joining them into child upserts makes a chain that must run strictly in order. It set the floor of the whole lane. Upsert children with external-ID relationship fields (`<Parent>__r.<Parent_Ext_Id__c>`) instead, which removes the read-back tasks.

# Evidence

a DAG model put a 62-task lane in 15 stages with an 11-task SaaS chain as the floor[^evidence]

[^evidence]: Field evidence
