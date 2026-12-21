---
type: "IDMC Lesson"
title: "v3 import spec for promotion: REUSE by default, OVERWRITE only the exported assets, mapping-task conflict flags"
description: "`POST /public/core/v3/import/<jobId>` body `{\"name\":..,\"importSpecification\":{\"defaultConflictResolution\":\"REUSE\",\"objectSpecification\":[{\"sourceObjectId\":\"<id>\",\"conflictResolution\":\"OVERWRITE\",\"additionalProviderFlags…"
tags: ["migration", "recipe"]
x-idmc-id: "L-MIG-115"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# v3 import spec for promotion: REUSE by default, OVERWRITE only the exported assets, mapping-task conflict flags

`POST /public/core/v3/import/<jobId>` body `{"name":..,"importSpecification":{"defaultConflictResolution":"REUSE","objectSpecification":[{"sourceObjectId":"<id>","conflictResolution":"OVERWRITE","additionalProviderFlags":[{"key":"mapping_conflict_policy_existing","value":"RETAIN|REPLACE"},{"key":"mapping_conflict_policy_new","value":"RESET"}]}]}}` (the provider flags go on MTT objects only, and RETAIN keeps persisted in-out values). Never OVERWRITE projects, folders, connections or runtime environments. Terminal states include PARTIAL_SUCCESS and CANCELLED, and upload returns NOT_STARTED. Export takes `?includeTagInformation=true`. The author marks this not yet run live. Refines [L-MIG-013](../migration/L-MIG-013.md).

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
