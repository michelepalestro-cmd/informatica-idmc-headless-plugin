---
type: "IDMC Lesson"
title: "Generated mappings can read Salesforce objects; a datetime source field failed source-definition validation"
description: "A spec-generated mapping with a Salesforce source ran: BaseAdapter typeSystem Salesforce, DataObject name = the object API name with objectType SINGLE and the data-object attributes owner / resource (as on a generated S…"
tags: ["cdi", "gotcha"]
x-idmc-id: "L-CDI-217"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-04"}]
stale_after: "2027-02-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Generated mappings can read Salesforce objects; a datetime source field failed source-definition validation

A spec-generated mapping with a Salesforce source ran: BaseAdapter typeSystem Salesforce, DataObject name = the object API name with objectType SINGLE and the data-object attributes owner / resource (as on a generated Salesforce target), adapter fields with Salesforce native types (Id = id, precision 18). The reader built SOQL from the declared fields ('SOQL is [SELECT Id FROM <object>]', 'Total Expected Records from Salesforce is N') and the stream joined a warehouse source. readOptions.queryAll is the 'Include archived and deleted rows' switch ('The use QueryAll attribute is set.') and readOptions.filterCondition the SOQL filter. A datetime field (SystemModstamp) on the same source made the session stop at start: 'Validating Source Definition <object>... Field SystemModstamp's precision is invalid', then 'The DTM process terminated unexpectedly', with precision/scale 29/0, 19/0 and 29/9 alike; an Id-only field list ran. Take the datetime field shape from one UI-authored Salesforce source, or read datetimes through a template task.

# Evidence

12 generated Salesforce-source mappings ran on a Secure Agent (8 reconcile mappings, 3 probes, 1 eight-flow queryAll probe); 3 datetime variants failed validation (2026-10-04)[^evidence]

[^evidence]: Field evidence
