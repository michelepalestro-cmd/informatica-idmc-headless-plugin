---
type: "IDMC Lesson"
title: "An integration user with object access can still miss fields: Salesforce answers 'No such column' (INVALID_FIELD) for a field its field-level security hides"
description: "A permission set can grant Read/Create on an object (Account) while the field permissions leave standard fields such as AccountNumber, Industry or Description unticked."
tags: ["connections", "gotcha", "404"]
x-idmc-id: "L-CONN-112"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An integration user with object access can still miss fields: Salesforce answers 'No such column' (INVALID_FIELD) for a field its field-level security hides

A permission set can grant Read/Create on an object (Account) while the field permissions leave standard fields such as AccountNumber, Industry or Description unticked. The API then behaves as if they do not exist: SOQL fails with INVALID_FIELD 'No such column ... on entity', describe omits them, and a mapping that reads or filters on them fails at run time. Before designing on a field, describe the object AS THE CONNECTION'S USER and keep to the fields it returns; when a business key is hidden, use one the user can see (for example a naming rule on a visible field) or ask the admin to tick the field permissions in the same permission set. A wholly invisible object answers INVALID_TYPE ('sObject type ... is not supported') and a 404 on describe.

# Evidence

Account readable, AccountNumber/Industry/Description invisible (INVALID_FIELD); Opportunity invisible (INVALID_TYPE, describe 404)[^evidence]

[^evidence]: Field evidence
