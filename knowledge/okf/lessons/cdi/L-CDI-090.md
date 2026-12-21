---
type: "IDMC Lesson"
title: "SaaS upsert task: columns aliased to API names, Upsert on an external id"
description: "`$Source$`: the warehouse connection plus a `customQuery` whose column aliases are the SaaS API field names."
tags: ["cdi", "recipe"]
x-idmc-id: "L-CDI-090"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# SaaS upsert task: columns aliased to API names, Upsert on an external id

`$Source$`: the warehouse connection plus a `customQuery` whose column aliases are the SaaS API field names. `$Target$`: `targetConnectionId=<sfConnId>`, `targetObject = objectName =` labels `= '<SObject>'`, pop `newObjectName`, `newObject=false`, `operationType='Upsert'`, `targetUpdateColumns=['<ExtId__c>']`, `truncateTarget=false`. If the self-hosted agent's connector does not work, set the task-level `runtimeEnvironmentId` to a hosted runtime and drop `agentId`. Order the tasks parent before child.

# Evidence

the SaaS block ran last in every full lane; linked children verified by count[^evidence]

[^evidence]: Field evidence
