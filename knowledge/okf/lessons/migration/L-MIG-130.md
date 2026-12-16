---
type: "IDMC Lesson"
title: "Convert synchronization tasks (DSS) to data transfer tasks (DTT): test parity, then /dtt/dss/convert/<assetId>"
description: "`GET <serverUrl>/dtt/dss/convert/test/<dssAssetId>` (IDS-SESSION-ID) returns {assetId, assetName, dttparity, errors[]} where errors explain why a sync task is not convertible."
tags: ["migration", "route"]
x-idmc-id: "L-MIG-130"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Convert synchronization tasks (DSS) to data transfer tasks (DTT): test parity, then /dtt/dss/convert/<assetId>

`GET <serverUrl>/dtt/dss/convert/test/<dssAssetId>` (IDS-SESSION-ID) returns {assetId, assetName, dttparity, errors[]} where errors explain why a sync task is not convertible. `POST <serverUrl>/dtt/dss/convert/<dssAssetId>` {projectId:<project or folder id>, skipSchedulerJob:false} creates a DTT with the same name and returns {originalAssetId, originalAssetName, status SUCCESS|FAILED, newAssetId, newAssetName, newAssetType:"DTT", errors}. The original DSS is kept (delete it yourself after verifying), and the schedule is carried over unless skipSchedulerJob is true, so avoid double-scheduled runs by unscheduling one of them.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
