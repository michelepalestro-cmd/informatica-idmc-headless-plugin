---
type: "IDMC Lesson"
title: "License read routes besides license/org: GET /public/core/v3/license/application and /license/edition"
description: "A CLI author's saved request collection calls `GET <baseApiUrl>/public/core/v3/license/application` and `GET <baseApiUrl>/public/core/v3/license/edition` (header `INFA-SESSION-ID`) next to `GET /public/core/v3/license/o…"
tags: ["ipu-licensing", "route", "404"]
x-idmc-id: "L-IPU-068"
x-idmc-kind: "ROUTE"
generated: {"by": "idmc-mp/kb", "at": "2026-11-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-11-19"}]
stale_after: "2027-03-19"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# License read routes besides license/org: GET /public/core/v3/license/application and /license/edition

A CLI author's saved request collection calls `GET <baseApiUrl>/public/core/v3/license/application` and `GET <baseApiUrl>/public/core/v3/license/edition` (header `INFA-SESSION-ID`) next to `GET /public/core/v3/license/org/<orgIdV3>`. No responses were saved, so treat them as candidate routes for the licence definitions of applications and editions: probe each once and read the 404 kind ([L-AUTH-012](../auth/L-AUTH-012.md)) before building on them.

# Evidence

Public third-party code read 2026-11-19 (confidence low: a comment or README claim); not probed here[^evidence]

[^evidence]: Field evidence
