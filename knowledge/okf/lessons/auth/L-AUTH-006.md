---
type: "IDMC Lesson"
title: "A zero-byte 200 is gateway prefix routing, not success"
description: "A 200 with `Content-Length: 0` and no Content-Type means the gateway routed the path prefix and nothing served it; a bogus sibling such as `/data360/search/api/v99/bogusZZZ` answered identically."
tags: ["auth", "gotcha"]
x-idmc-id: "L-AUTH-006"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-26"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-26"}]
stale_after: "2026-11-23"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A zero-byte 200 is gateway prefix routing, not success

A 200 with `Content-Length: 0` and no Content-Type means the gateway routed the path prefix and nothing served it; a bogus sibling such as `/data360/search/api/v99/bogusZZZ` answered identically. It was seen on every `data360` path of one pod while CDGC was licensed there, both with the three identity headers and with Bearer alone. Assert on body shape and Content-Type, never on status alone, and treat the case as a deployment question, not an entitlement ticket.

# Evidence

Real and bogus data360 paths both 200 with 0 bytes; header variants identical (2026-07-26)[^evidence]

[^evidence]: Field evidence
