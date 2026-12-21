---
type: "IDMC Lesson"
title: "A 200 can be fake: never report a zero-byte 200 or a 200 that carries login HTML"
description: "A `200` with `Content-Length: 0` and no `Content-Type` means a gateway routed the prefix and nothing is serving: `GET /data360/search/api/v99/bogusZZZ` also returned 200 with 0 bytes, while the control `GET /api/v2/bogu…"
tags: ["claude-method", "law", "404"]
x-idmc-id: "L-METHOD-025"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 200 can be fake: never report a zero-byte 200 or a 200 that carries login HTML

A `200` with `Content-Length: 0` and no `Content-Type` means a gateway routed the prefix and nothing is serving: `GET /data360/search/api/v99/bogusZZZ` also returned 200 with 0 bytes, while the control `GET /api/v2/bogusZZZnope` returned `404 "Resource not found"` (that plane is real). A `200` carrying the identity-service login page means the wrong plane or header, or a stale session. Assert on the body shape, not the status.

# Evidence

Bogus-twin A/B on a real org; a record read reported as 200 was login HTML and fooled a slide and a first check[^evidence]

[^evidence]: Field evidence
