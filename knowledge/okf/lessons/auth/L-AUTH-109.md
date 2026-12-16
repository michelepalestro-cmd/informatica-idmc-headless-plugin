---
type: "IDMC Lesson"
title: "Read the org's trusted IP ranges with GET /public/core/v3/Orgs/<orgId>/TrustedIP"
description: "`GET /public/core/v3/Orgs/<orgId>/TrustedIP` with `INFA-SESSION-ID` returns the org's trusted IP address ranges (`<orgId>` = `userInfo.orgId` from the v3 login)."
tags: ["auth", "route"]
x-idmc-id: "L-AUTH-109"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Read the org's trusted IP ranges with GET /public/core/v3/Orgs/<orgId>/TrustedIP

`GET /public/core/v3/Orgs/<orgId>/TrustedIP` with `INFA-SESSION-ID` returns the org's trusted IP address ranges (`<orgId>` = `userInfo.orgId` from the v3 login). Check it before running automation from a new egress IP, because logins from outside the ranges are refused. Only the read is implemented and it has no tests; no write verb was seen.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
