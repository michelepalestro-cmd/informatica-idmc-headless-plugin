---
type: "IDMC Lesson"
title: "Org encryption key rotation interval: GET/PATCH /public/core/v3/key/rotationSettings (Key Admin role)"
description: "`GET <baseApiUrl>/public/core/v3/key/rotationSettings` (INFA-SESSION-ID) returns {orgId, validRotationIntervals:[\"90_DAYS\",\"120_DAYS\",\"180_DAYS\",\"365_DAYS\"], rotationInterval}."
tags: ["environment-ops", "route"]
x-idmc-id: "L-ENV-144"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Org encryption key rotation interval: GET/PATCH /public/core/v3/key/rotationSettings (Key Admin role)

`GET <baseApiUrl>/public/core/v3/key/rotationSettings` (INFA-SESSION-ID) returns {orgId, validRotationIntervals:["90_DAYS","120_DAYS","180_DAYS","365_DAYS"], rotationInterval}. Change it with `PATCH` on the same path, body {"rotationInterval":"120_DAYS"} (the doc's example line says POST; the method table says PATCH). Both need the Key Admin role, which ordinary org admins do not hold by default.

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
