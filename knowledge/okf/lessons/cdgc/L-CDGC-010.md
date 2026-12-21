---
type: "IDMC Lesson"
title: "Every CDGC route is probe-derived: no vendor CDGC API guide was held"
description: "No Informatica CDGC REST guide was available, so every data360/ccgf route in this KB comes from live probes and browser network captures, not vendor documentation."
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-010"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-07-25"}
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every CDGC route is probe-derived: no vendor CDGC API guide was held

No Informatica CDGC REST guide was available, so every data360/ccgf route in this KB comes from live probes and browser network captures, not vendor documentation. Treat them as lower confidence than vendor-documented CAI or CDQ routes, record host, header, verb, code and date for each verdict, and re-probe when the platform build changes.

# Evidence

Provenance review of the endpoint corpus[^evidence]

[^evidence]: Field evidence
