---
type: "IDMC Lesson"
title: "Read effective licences from the licence service; its limits read -1 and hide the job cap"
description: "`GET https://<pod>.<domain>.informaticacloud.com/license-service/api/v1/OrgLicenseAssignment('<orgIdV3>')/EffectiveLicenses()` with `IDS-SESSION-ID: <v2 icSessionId>` and `Accept: application/json` returns `active[]` (i…"
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-072"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read effective licences from the licence service; its limits read -1 and hide the job cap

`GET https://<pod>.<domain>.informaticacloud.com/license-service/api/v1/OrgLicenseAssignment('<orgIdV3>')/EffectiveLicenses()` with `IDS-SESSION-ID: <v2 icSessionId>` and `Accept: application/json` returns `active[]` (id, name) and `limits{}`. The console calls it, and it confirmed MDM and CLAIRE GPT entitlements that `products[]` omitted. Every limit read -1 (32 in one org, 76 in another), including in an org that had just hit a 10,000 jobs/month cap, so the job cap cannot be read here.

# Evidence

Readouts in two orgs (2026-09-28); the console's licence call confirmed MDM (2026-07-06)[^evidence]

[^evidence]: Field evidence
