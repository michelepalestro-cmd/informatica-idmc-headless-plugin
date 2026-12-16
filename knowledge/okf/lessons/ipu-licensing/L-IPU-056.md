---
type: "IDMC Lesson"
title: "Meter allocations and usage behind Administrator > Metering, and why a trial org's '10,000' is compute-unit hours, not the job cap"
description: "The Metering page reads two services (captured from the page's own requests with the browser session, cookies plus XSRF; the same calls with a REST session header are untested): `GET https://<pod>.<domain>.informaticacl…"
tags: ["ipu-licensing", "route"]
x-idmc-id: "L-IPU-056"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-02"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-02"}]
stale_after: "2027-01-30"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Meter allocations and usage behind Administrator > Metering, and why a trial org's '10,000' is compute-unit hours, not the job cap

The Metering page reads two services (captured from the page's own requests with the browser session, cookies plus XSRF; the same calls with a REST session header are untested): `GET https://<pod>.<domain>.informaticacloud.com/license-service/api/v1/metering/org/('<orgIdV3>')/instances?aggregatedMeterOnly=true` returns each meter with `strMaxValue` and `strUsed`, and `POST https://<pod>.<domain>.informaticacloud.com/metering-service/api/v1/metering/org/('<orgIdV3>')/queryAggregatedMeterData` with `{"orgId":"<orgIdV3>","meterId":"<meterId>","dataGranularity":["ALL"],"startTime":"<iso>","endTime":"<iso>"}` returns allocation, remaining and daily average. On a trial-edition org the page showed one service, 'Org Consumption', with three meters at max 10,000 and used 0 (Data Integration with Advanced Serverless, Advanced Data Integration, Advanced DI with Advanced Serverless). These are serverless compute-unit hours; Secure Agent jobs do not draw from them, so they say nothing about the monthly job limit ([L-IPU-041](../ipu-licensing/L-IPU-041.md)). `GET .../license-service/api/v1/OrgLicenseAssignment('<orgIdV3>')/Views()` names the base edition (for example 'Intelligent Data Management Cloud Trial'), which identifies a trial org before you plan job volumes, while its `EffectiveLicenses()` limits still read -1 and the Licenses page has no jobs row ([L-AUTH-072](../auth/L-AUTH-072.md)). No API exposes the jobs cap on such an org: assume the 10,000 jobs a month seen on a sibling org until the vendor confirms otherwise, and budget test rounds in jobs ([L-IPU-058](../ipu-licensing/L-IPU-058.md)).

# Evidence

Read on one trial org: Licenses page with 3 trial licences and no Jobs row; 32 EffectiveLicenses limits, all -1; the Views() edition name; 3 Org Consumption meters at 10,000 max and 0 used (2026-09-29); job counts from the activity log after the test rounds (2026-10-01/02)[^evidence]

[^evidence]: Field evidence
