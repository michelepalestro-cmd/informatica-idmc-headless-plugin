---
type: "IDMC Lesson"
title: "A Decision whose branches all end must have no outgoing link"
description: "If every branch of a Decision ends in End or a Jump, the Decision must have no outgoing link; otherwise publish fails with 'Link definition error: /process/flow/links/link[...]'."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-135"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A Decision whose branches all end must have no outgoing link

If every branch of a Decision ends in End or a Jump, the Decision must have no outgoing link; otherwise publish fails with 'Link definition error: /process/flow/links/link[...]'. The long 'ActiveVOS specific extension function used' list in itemStatusDetail is noise; the real error is at its end.

# Evidence

publish ERROR, then SUCCESS after the link was removed (2026-10-08)[^evidence]

[^evidence]: Field evidence
