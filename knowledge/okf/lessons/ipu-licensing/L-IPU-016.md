---
type: "IDMC Lesson"
title: "A monthly IPU quantity read as annual (or the reverse) is wrong twelvefold"
description: "Tools that store an IPU quantity or its cost as a bare number invite a 12x error: one estimate reported a monthly commitment as a yearly figure."
tags: ["ipu-licensing", "gotcha"]
x-idmc-id: "L-IPU-016"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-08-17"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-17"}]
stale_after: "2026-12-15"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A monthly IPU quantity read as annual (or the reverse) is wrong twelvefold

Tools that store an IPU quantity or its cost as a bare number invite a 12x error: one estimate reported a monthly commitment as a yearly figure. Keep the unit in variable names and outputs, and model consumption as IPUs per month.

# Evidence

Error caught in a one-pager (2026-08-17)[^evidence]

[^evidence]: Field evidence
