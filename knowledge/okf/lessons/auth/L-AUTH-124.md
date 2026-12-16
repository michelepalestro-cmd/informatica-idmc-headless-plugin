---
type: "IDMC Lesson"
title: "Treat 403 with error.code AUTH_01 as an expired session, like 401"
description: "A maintained IDMC ingestion client classifies an auth failure as HTTP 401 or HTTP 403 whose v3 envelope has `error.code == \"AUTH_01\"`, and on either logs in again once and resends."
tags: ["auth", "gotcha", "403", "HTTP 401", "HTTP 403"]
x-idmc-id: "L-AUTH-124"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Treat 403 with error.code AUTH_01 as an expired session, like 401

A maintained IDMC ingestion client classifies an auth failure as HTTP 401 or HTTP 403 whose v3 envelope has `error.code == "AUTH_01"`, and on either logs in again once and resends. A plain 403 with any other code is a real permission error and must not trigger a relogin loop. Add AUTH_01 to the relogin trigger of [L-AUTH-102](../auth/L-AUTH-102.md).

# Evidence

Public third-party code read 2026-11-19 (confidence medium: code or a guide); not probed here[^evidence]

[^evidence]: Field evidence
