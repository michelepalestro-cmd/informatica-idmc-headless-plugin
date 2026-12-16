---
type: "IDMC Lesson"
title: "Subprocess outputs need an explicit output mapping, and a callee fault is caught around the Subprocess step"
description: "A Subprocess step returns results only through `<output><operation source=\"field\" to=\"temp.<x>\"><calleeOutput></operation></output>`, with the callee's outputs declared in `outputDef`; there is no same-name automatic ma…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-137"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Subprocess outputs need an explicit output mapping, and a callee fault is caught around the Subprocess step

A Subprocess step returns results only through `<output><operation source="field" to="temp.<x>"><calleeOutput></operation></output>`, with the callee's outputs declared in `outputDef`; there is no same-name automatic mapping. A fault in the callee (for example `util:parseXML` on malformed XML: 'Error evaluating function xmlStringToElement - SAXParseException ...') is caught by an eventContainer (catch) around the Subprocess step, so a thin listener can call a handler subprocess and send any fault to an error queue.

# Evidence

good and malformed payloads through a parse subprocess: outputs mapped only with the explicit mapping, the parse fault caught (2026-10-08)[^evidence]

[^evidence]: Field evidence
