---
type: "IDMC Lesson"
title: "v3 folder create also refuses a dot (400); FRS MoveEntities to a missing target answers HTTP 200 with XFER_500 per entity"
description: "POST /public/core/v3/projects/<id>/folders with a name containing '.' returns 400 (like projects, L-MIG-075): create it with '_' and rename it through FRS PATCH Folders('<id>') {name}."
tags: ["migration", "gotcha", "400", "HTTP 200", "XFER_500"]
x-idmc-id: "L-MIG-079"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 folder create also refuses a dot (400); FRS MoveEntities to a missing target answers HTTP 200 with XFER_500 per entity

POST /public/core/v3/projects/<id>/folders with a name containing '.' returns 400 (like projects, [L-MIG-075](../migration/L-MIG-075.md)): create it with '_' and rename it through FRS PATCH Folders('<id>') {name}. And FRS /frs/v1/MoveEntities with a null or wrong targetLocationId still answers HTTP 200: the failure is in value[].resultValue = 'XFER_500 INTERNAL_SERVER_ERROR'. Check resultValue for every entity and stop before any follow-up (tagging) when one failed.

# Evidence

folder create 400 with a dot, 201 without; 11 moves 200/XFER_500, then 11 moves OK after the fix[^evidence]

[^evidence]: Field evidence
