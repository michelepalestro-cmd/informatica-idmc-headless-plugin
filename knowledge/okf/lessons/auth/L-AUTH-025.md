---
type: "IDMC Lesson"
title: "FRS, runtime selections, the licence service and the -ing plane take the v2 session in IDS-SESSION-ID"
description: "`https://<pod>.<domain>.informaticacloud.com/frs/api/v1/...` (or `/frs/v1/...`), `/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` and `/license-service/api/v1/...` take the v2 `icSessionId` in header `IDS-SESSI…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-025"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# FRS, runtime selections, the licence service and the -ing plane take the v2 session in IDS-SESSION-ID

`https://<pod>.<domain>.informaticacloud.com/frs/api/v1/...` (or `/frs/v1/...`), `/runtime/api/v2/runtimeEnvironment/<reId>/selections/ui` and `/license-service/api/v1/...` take the v2 `icSessionId` in header `IDS-SESSION-ID`. Sent `INFA-SESSION-ID`, the FRS and selections routes return the login HTML with status 200, which a script can mistake for success. The Database Ingestion plane on `<pod>-ing` also worked with `IDS-SESSION-ID`; the helpers sent `IDS-SESSION-ID`, `INFA-SESSION-ID` and `icSessionId` together there, so the minimal header was not isolated.

# Evidence

FRS moves and deletes, selections GET/PUT, licence reads and DBMI calls worked with IDS-SESSION-ID; login HTML with INFA-SESSION-ID (2026-09-28)[^evidence]

[^evidence]: Field evidence
