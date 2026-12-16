---
type: "IDMC Lesson"
title: "pmdtm exit codes: 127 missing library, 134 SIGABRT, 137 OOM kill"
description: "Exit 127 means the native loader could not find a shared library; raising `-Xmx` or the DIS heap does nothing for it, run `ldd` on the binary."
tags: ["agent", "law"]
x-idmc-id: "L-AGENT-061"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-06-28"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-06-28"}]
stale_after: "2026-10-26"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# pmdtm exit codes: 127 missing library, 134 SIGABRT, 137 OOM kill

Exit 127 means the native loader could not find a shared library; raising `-Xmx` or the DIS heap does nothing for it, run `ldd` on the binary. Exit 134 is SIGABRT (seen from the same missing library and from a preview connector build). Exit 137 is an OOM kill and leaves a heap trace.

# Evidence

0 OutOfMemoryError among 1,965 exit-127 failures (2026-06-28)[^evidence]

[^evidence]: Field evidence
