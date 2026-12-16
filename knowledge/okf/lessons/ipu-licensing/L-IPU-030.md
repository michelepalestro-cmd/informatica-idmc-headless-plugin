---
type: "IDMC Lesson"
title: "Read the org's active licences and limits from the licence service's EffectiveLicenses()"
description: "`GET https://<pod>.<domain>.informaticacloud.com/license-service/api/v1/OrgLicenseAssignment('<orgIdV3>')/EffectiveLicenses()` with headers `IDS-SESSION-ID: <session>` and `Accept: application/json` (the call the consol…"
tags: ["ipu-licensing", "route", "469"]
x-idmc-id: "L-IPU-030"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read the org's active licences and limits from the licence service's EffectiveLicenses()

`GET https://<pod>.<domain>.informaticacloud.com/license-service/api/v1/OrgLicenseAssignment('<orgIdV3>')/EffectiveLicenses()` with headers `IDS-SESSION-ID: <session>` and `Accept: application/json` (the call the console itself makes) returns `active[]` (each `{id, name}`; one org listed 469 active licences, including CLAIRE GPT, clairegpt.core and ai.agent.engineering.designer while the login `products[]` said only Integration Cloud) and `limits{}` (licence id -> value). Every limit read -1 in two orgs (32 and 76 limits), including one that had just hit a monthly job cap, so this call does not reveal the cap ([L-IPU-041](../ipu-licensing/L-IPU-041.md)).

# Evidence

active[] read (2026-07-09); limits all -1 in two orgs (2026-09-28)[^evidence]

[^evidence]: Field evidence
