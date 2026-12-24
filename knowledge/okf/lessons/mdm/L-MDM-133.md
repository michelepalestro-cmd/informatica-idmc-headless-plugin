---
type: "IDMC Lesson"
title: "MDM jobs start over REST once a job definition exists: POST /job/public/api/v1/jobInstance/<process type>"
description: "`POST <mdm host>/job/public/api/v1/jobInstance/Ingress` (or `/MatchMerge`) with `{\"jobDefinitionId\": \"<definition guid>\"}` answers 200 with the job `id`."
tags: ["mdm", "overturned"]
x-idmc-id: "L-MDM-133"
x-idmc-kind: "OVERTURNED"
generated: {"by": "idmc-mp/kb", "at": "2026-12-24"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-24"}]
stale_after: "2027-04-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# MDM jobs start over REST once a job definition exists: POST /job/public/api/v1/jobInstance/<process type>

`POST <mdm host>/job/public/api/v1/jobInstance/Ingress` (or `/MatchMerge`) with `{"jobDefinitionId": "<definition guid>"}` answers 200 with the job `id`. Follow it with `GET <mdm host>/ui-config-app/api/services/job/api/v2/jobInstance/<id>?details=true`: `_meta.state`, then each step with its times and record counts. The definition is made once in the Business 360 Console or saved as a jobDefinition object ([L-MDM-132](../mdm/L-MDM-132.md)). Start a job once; after an unclear answer look in My Jobs before starting it again. Overturns [L-MDM-016](../mdm/L-MDM-016.md).

# Evidence

Ingress and Match and Merge jobs started and followed to SUCCESS without the console (2026-12-23/24)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-MDM-016](../mdm/L-MDM-016.md)
