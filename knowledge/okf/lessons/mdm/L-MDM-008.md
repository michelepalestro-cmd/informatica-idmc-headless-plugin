---
type: "IDMC Lesson"
title: "Gate on the ingest POST, with a fake entity name as the control"
description: "`POST https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<be>?sourceSystem=<src>` returns 404 \"The requested metadata with GUID <be> cannot be found during load\" while nothing is deploy…"
tags: ["mdm", "recipe", "404"]
x-idmc-id: "L-MDM-008"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-07-27"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-27"}]
stale_after: "2026-11-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Gate on the ingest POST, with a fake entity name as the control

`POST https://<pod>-mdm.<domain>.informaticacloud.com/business-entity/public/api/v1/entity/<be>?sourceSystem=<src>` returns 404 "The requested metadata with GUID <be> cannot be found during load" while nothing is deployed under that name, and flips to 201 (or a validation 400) once it is. Send the same call with a fabricated name (`ZZFAKEENTITY`): it must stay 404, and if the fake name ever succeeds, discard the run. Keep the probe body invalid so no junk record is written. Corroborate an empty org with the unfiltered `GET /public/core/v3/objects?limit=5` (count 1, a single Default project). This makes the one UI step machine-checkable.

# Evidence

identical 404 for three real-looking names and the fake one on an empty org (2026-07-26/27); 201 on a deployed entity (2026-07-08)[^evidence]

[^evidence]: Field evidence
