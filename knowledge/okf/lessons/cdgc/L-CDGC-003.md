---
type: "IDMC Lesson"
title: "A helper that sends only the v3 session header gets 401 on data360"
description: "Calling data360 through a generic helper that sends only `INFA-SESSION-ID` returned 401, while the same call with the minted Bearer JWT plus `IDS-SESSION-ID` and `X-INFA-ORG-ID` succeeded."
tags: ["cdgc", "gotcha", "401"]
x-idmc-id: "L-CDGC-003"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-06-28"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A helper that sends only the v3 session header gets 401 on data360

Calling data360 through a generic helper that sends only `INFA-SESSION-ID` returned 401, while the same call with the minted Bearer JWT plus `IDS-SESSION-ID` and `X-INFA-ORG-ID` succeeded. Route every data360/ccgf call through one CDGC auth helper that owns the JWT cache.

# Evidence

401 through the generic helper vs 201 through the CDGC helper on the same run call[^evidence]

[^evidence]: Field evidence
