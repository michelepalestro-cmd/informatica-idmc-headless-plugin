---
type: "IDMC Lesson"
title: "A content-API PATCH that links a term to an asset also starts a 'Content Publish Task' job"
description: "`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<assetIdentity>?scheme=internal` with `[{\"operation\":\"add\",\"segment\":\"glossary\",\"items\":[{\"core.identity\":\"<termIdentity>\"}]}]` (L-CDGC-056…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-173"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-07"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A content-API PATCH that links a term to an asset also starts a 'Content Publish Task' job

`PATCH https://idmc-api.<domain>.informaticacloud.com/data360/content/v1/assets/<assetIdentity>?scheme=internal` with `[{"operation":"add","segment":"glossary","items":[{"core.identity":"<termIdentity>"}]}]` ([L-CDGC-056](../cdgc/L-CDGC-056.md)) is followed by one CDGC system job 'Content Publish Task' (job category SYSTEM_JOB), exactly like a domain or term create ([L-CDGC-153](../cdgc/L-CDGC-153.md)). A link script that sends one PATCH per link therefore costs one catalog job per link, so a plan that counts glossary PATCHes as free under-counts by the number of links. Budget one job per PATCH, or batch the links in one publish call ([L-CDGC-174](../cdgc/L-CDGC-174.md)). The v2 activity-log job windows did not move after 28 of these jobs, so a guard that reads only the activity log misses them ([L-IPU-055](../ipu-licensing/L-IPU-055.md)). Whether a rule-occurrence publish ([L-CDGC-161](../cdgc/L-CDGC-161.md)) starts one is untested: the job list cannot answer it afterwards ([L-CDGC-175](../cdgc/L-CDGC-175.md)), so read the list within minutes of the first publish.

# Evidence

One glossary-link PATCH followed by 1 Content Publish Task within 40 s; activity-log windows unchanged after 28 such jobs[^evidence]

[^evidence]: Field evidence
