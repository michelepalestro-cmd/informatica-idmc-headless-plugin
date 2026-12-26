---
type: "IDMC Lesson"
title: "A text date from a flat file needs the session's format, or the row is dropped"
description: "The default session format is MM/DD/YYYY HH24:MI:SS.US: a date without microseconds arrived as NULL, TT_11023 dropped the row, and the task ended as a warning (state 2) with the other targets loaded."
tags: ["cdi", "gotcha", "TT_11023"]
x-idmc-id: "L-CDI-339"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-12-25"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-12-25"}]
stale_after: "2027-04-24"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A text date from a flat file needs the session's format, or the row is dropped

The default session format is MM/DD/YYYY HH24:MI:SS.US: a date without microseconds arrived as NULL, TT_11023 dropped the row, and the task ended as a warning (state 2) with the other targets loaded. Compare rows per target, not only the task state.

# Evidence

300 of 300 rows dropped, then 300 of 300 loaded with .000000 (2026-12-25)[^evidence]

[^evidence]: Field evidence
