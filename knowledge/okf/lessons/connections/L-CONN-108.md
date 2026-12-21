---
type: "IDMC Lesson"
title: "A Salesforce SOURCE in a mapping built without the designer: typeSystem Salesforce, objectAttributes owner/resource, Salesforce native types, the SOQL filter in readOptions.filterCondition"
description: "Copy the shape of an exported Salesforce source: data adapter typeSystem 'Salesforce', objectType SINGLE; DataObject objectType TABLE with objectAttributes owner='' and resource='' (not tableType); each field with its S…"
tags: ["connections", "recipe"]
x-idmc-id: "L-CONN-108"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Salesforce SOURCE in a mapping built without the designer: typeSystem Salesforce, objectAttributes owner/resource, Salesforce native types, the SOQL filter in readOptions.filterCondition

Copy the shape of an exported Salesforce source: data adapter typeSystem 'Salesforce', objectType SINGLE; DataObject objectType TABLE with objectAttributes owner='' and resource='' (not tableType); each field with its Salesforce nativeType (id, string, reference, picklist, currency precision 18 scale 2, date, datetime) and javaType java.lang.String / BigDecimal / Timestamp; the WHERE condition (SOQL) goes in readOptions.filterCondition, for example IsLatest = true or AccountNumber LIKE 'X%'. Base64 fields such as ContentVersion.VersionData arrive as a String (Maximum Base64 Body Size, default 7 MB). Several objects in one mapping are separate flows; a Joiner of two Salesforce sources collides on Id/Name, so land them separately and join in the warehouse. Avoid boolean fields when the generator has no proven boolean type: derive them (IIF on StageName).

# Evidence

2 generated mappings (2 and 1 Salesforce sources) import valid on the first try; shape diffed against exported Salesforce sources[^evidence]

[^evidence]: Field evidence
