---
type: "IDMC Lesson"
title: "Read custom IPU alert thresholds: GET /public/core/v3/metering/ipuAlert/org('<orgId>')[/viewTagsPreference]"
description: "`GET <baseApiUrl>/public/core/v3/metering/ipuAlert/org('<orgId>')` (OData-style key in parentheses, quoted) returns per-org alerts {orgName, orgId, parentOrgId (null unless sub-org), thresholdValue, ipuConsumed, ipuThre…"
tags: ["ipu-licensing", "route"]
x-idmc-id: "L-IPU-069"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read custom IPU alert thresholds: GET /public/core/v3/metering/ipuAlert/org('<orgId>')[/viewTagsPreference]

`GET <baseApiUrl>/public/core/v3/metering/ipuAlert/org('<orgId>')` (OData-style key in parentheses, quoted) returns per-org alerts {orgName, orgId, parentOrgId (null unless sub-org), thresholdValue, ipuConsumed, ipuThresholdPrefType ABSOLUTE|PERCENTAGE}. Append `/viewTagsPreference` for project/folder-scoped alerts {projectName, folderName (null for project-level), thresholdValue, currentConsumption, ipuThresholdPrefType}. Read-only in the public API; thresholds are configured in the UI.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
