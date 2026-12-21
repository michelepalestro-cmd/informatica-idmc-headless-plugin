---
type: "IDMC Lesson"
title: "The auth plane is a property of the host and path; never mix planes"
description: "IDMC serves roughly ten auth planes, each with its own host and header: v2 `icSessionId` on `<serverUrl>/api/v2/*`; v3 `INFA-SESSION-ID` on `/saas/public/core/v3/*`; `IDS-SESSION-ID` on the pod host's FRS, runtime-selec…"
tags: ["auth", "law"]
x-idmc-id: "L-AUTH-001"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-09-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-28"}]
stale_after: "2027-01-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The auth plane is a property of the host and path; never mix planes

IDMC serves roughly ten auth planes, each with its own host and header: v2 `icSessionId` on `<serverUrl>/api/v2/*`; v3 `INFA-SESSION-ID` on `/saas/public/core/v3/*`; `IDS-SESSION-ID` on the pod host's FRS, runtime-selection and licence services and on `<pod>-ing` and `<pod>-dqprofile`; the identity three-header set on `idmc-api.<domain>`, `cdgc-api.<domain>` and `<pod>-mdm`; `INFA-SESSION-ID` on `<pod>-cai`; no header on anonymous CAI. A credential on the wrong plane fails convincingly: a 200 carrying the identity-service login page, a misleading 404, or a 401. Choose the header from the host/path map, not from whichever login you happen to hold.

# Evidence

Plane table from about 360 live host/header/path combinations (2026-07-25); per-service route tests 2026-09-22 to 09-24; login HTML from FRS and selections routes sent INFA-SESSION-ID (2026-09-28)[^evidence]

[^evidence]: Field evidence
