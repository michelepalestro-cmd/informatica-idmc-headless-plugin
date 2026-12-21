---
type: "IDMC Lesson"
title: "Address a business entity by its runtime id (for example c360.person), never by its design GUID"
description: "The record API addresses entities by their runtime metadata id, such as `c360.person`: `GET https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/c360.person/<recordId>`."
tags: ["mdm", "overturned", "404"]
x-idmc-id: "L-MDM-006"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-07-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-08"}]
stale_after: "2026-11-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Address a business entity by its runtime id (for example c360.person), never by its design GUID

The record API addresses entities by their runtime metadata id, such as `c360.person`: `GET https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/c360.person/<recordId>`. Using the design or FRS GUID returns 404 "metadata ... cannot be found during load" even on a live runtime, which looks exactly like an undeployed model. An early-July "deploy wall" was this identifier mistake. Supersedes [L-MDM-059](../mdm/L-MDM-059.md).

# Evidence

404 with the design GUID, 200 with the runtime id on the same live runtime; hundreds of active records already present (2026-07-06); 201 ingests (2026-07-08)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-059](../mdm/L-MDM-059.md)
