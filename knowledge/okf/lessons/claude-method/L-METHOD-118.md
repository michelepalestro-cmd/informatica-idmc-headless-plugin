---
type: "IDMC Lesson"
title: "Browser checks read CSS-transformed text: compare case-insensitively"
description: "Playwright's `inner_text` returns the text as rendered, so a heading or label styled `text-transform: uppercase` comes back upper-cased and an exact-case check fails on a correct page."
tags: ["claude-method", "gotcha"]
x-idmc-id: "L-METHOD-118"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-09-30"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-30"}]
stale_after: "2027-01-28"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Browser checks read CSS-transformed text: compare case-insensitively

Playwright's `inner_text` returns the text as rendered, so a heading or label styled `text-transform: uppercase` comes back upper-cased and an exact-case check fails on a correct page. Normalise case and whitespace before comparing, and look at the screenshot before calling a UI check a defect.

# Evidence

two false FAILs on correct pages, confirmed by their screenshots (2026-09-30)[^evidence]

[^evidence]: Field evidence
