---
type: "IDMC Lesson"
title: "403 APP_13401 and 500 CMN_001 under /api/v2/agent/* are router artifacts"
description: "`GET /api/v2/agent/<bogus>` returns 403 `APP_13401` and `GET /api/v2/agent/<bogus>/<id>` returns 500 `CMN_001`, byte-identical to the answers from `POST /api/v2/agent/service`."
tags: ["agent", "law", "403", "500", "APP_13401", "CMN_001"]
x-idmc-id: "L-AGENT-031"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# 403 APP_13401 and 500 CMN_001 under /api/v2/agent/* are router artifacts

`GET /api/v2/agent/<bogus>` returns 403 `APP_13401` and `GET /api/v2/agent/<bogus>/<id>` returns 500 `CMN_001`, byte-identical to the answers from `POST /api/v2/agent/service`. They prove neither the presence nor the absence of a handler; never cite them either way. Bogus-twin error codes, not only 200s.

# Evidence

Bogus twins byte-identical (2026-07-26)[^evidence]

[^evidence]: Field evidence

# Replaces

* [L-AGENT-085](../agent/L-AGENT-085.md)
