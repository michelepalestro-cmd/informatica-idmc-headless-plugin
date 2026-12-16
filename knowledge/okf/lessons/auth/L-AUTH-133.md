---
type: "IDMC Lesson"
title: "TrustedIP PUT overwrites all ranges; enabling it from automation can lock out your own callers"
description: "`PUT <baseApiUrl>/public/core/v3/Orgs/<orgId>/TrustedIP` body {\"enableIP\":true, \"ipRanges\":[{\"startIP\":\"<a.b.c.d>\",\"endIP\":\"<a.b.c.d>\"}]} replaces every existing range (read with GET first and merge), and enableIP:true…"
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-133"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# TrustedIP PUT overwrites all ranges; enabling it from automation can lock out your own callers

`PUT <baseApiUrl>/public/core/v3/Orgs/<orgId>/TrustedIP` body {"enableIP":true, "ipRanges":[{"startIP":"<a.b.c.d>","endIP":"<a.b.c.d>"}]} replaces every existing range (read with GET first and merge), and enableIP:true requires at least one range. Include the egress IPs of every script host, agent-side caller and admin before enabling, or logins from elsewhere are refused. A sub-org's ranges are independent of its parent's, so set each org separately. Refines [L-AUTH-109](../auth/L-AUTH-109.md).

# Evidence

Public third-party code read 2026-11-19 (confidence high: code plus its tests, change notes or live-check notes, or vendor documentation bundled in the repository); not probed here[^evidence]

[^evidence]: Field evidence
