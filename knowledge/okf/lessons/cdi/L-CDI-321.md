---
type: "IDMC Lesson"
title: "Update-Mode: PARTIAL works on six v2 resources; collection entries need their key fields"
description: "Vendor docs list partial mode (header `Update-Mode: PARTIAL`, JSON only, include `@type`) for v2 connection, fwConfig, masterTemplate, mttask, schedule and workflow; everything else is full replace."
tags: ["cdi", "fact"]
x-idmc-id: "L-CDI-321"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Update-Mode: PARTIAL works on six v2 resources; collection entries need their key fields

Vendor docs list partial mode (header `Update-Mode: PARTIAL`, JSON only, include `@type`) for v2 connection, fwConfig, masterTemplate, mttask, schedule and workflow; everything else is full replace. To change one entry inside a collection, send that entry's key: fwConfig.fwColumn by name; masterTemplate.mtParameter by name+type; mttask mtTaskInOutParameter, mtTaskOverriddenField by name, mtTaskParameter by name+type, sequenceDefinition by txName, extendedObject.objects by name; workflow.workflowTask by taskId. Example: swap a mapping task's source connection with {"@type":"mtTask","parameters":[{"@type":"mtTaskParameter","name":"$Src$","type":"EXTENDED_SOURCE","sourceConnectionId":"<id>"}]}. Refines [L-CONN-142](../connections/L-CONN-142.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
