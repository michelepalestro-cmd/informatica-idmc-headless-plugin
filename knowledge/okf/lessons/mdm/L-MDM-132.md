---
type: "IDMC Lesson"
title: "The MDM model can be written over REST: the console's metadata API reads, creates and updates its objects"
description: "`GET`, `POST` and `PUT https://<pod>-mdm.<domain>.informaticacloud.com/metadata/api/v2/objects/<type>[/<guid>]` with the three-header set of L-MDM-003 work for businessEntity, enrichmentProviderMapping, enrichmentScenar…"
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-132"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The MDM model can be written over REST: the console's metadata API reads, creates and updates its objects

`GET`, `POST` and `PUT https://<pod>-mdm.<domain>.informaticacloud.com/metadata/api/v2/objects/<type>[/<guid>]` with the three-header set of [L-MDM-003](../mdm/L-MDM-003.md) work for businessEntity, enrichmentProviderMapping, enrichmentScenarioGroup and jobDefinition; other types (matchConfig, sourceSystem, sourceRankingTemplate) were read the same way. POST creates, PUT updates and needs the live `_meta` in the body. A refusal lists every fault in `errorDetail.details[].message`. The route is the console's own and undocumented, so it can change with a release: export the object first and read it back after. Tool: `toolkit/lib/idmc_mdm.py`. Overturns [L-MDM-005](../mdm/L-MDM-005.md), whose sweep tried other paths.

# Evidence

A business entity with about 120 fields, its cleaning mapping and group, and several job definitions saved and read back in a live org (2026-12-23/24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-005](../mdm/L-MDM-005.md)
* [L-MDM-063](../mdm/L-MDM-063.md)
