---
type: "IDMC Lesson"
title: "The process engine adds about 1.8-2 GB of RAM to an agent host"
description: "Adding the CAI process engine to an agent added roughly 1.8-2 GB of RAM (it ran with `-Xmx1536M`)."
tags: ["cai", "perf"]
x-idmc-id: "L-CAI-075"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-04"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-04"}]
stale_after: "2026-11-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The process engine adds about 1.8-2 GB of RAM to an agent host

Adding the CAI process engine to an agent added roughly 1.8-2 GB of RAM (it ran with `-Xmx1536M`). Check free memory first, watch for a first-start crash loop, and raise the heap if it runs out of memory. For scale, an agent without CAI showed 8 base engines and a fully enabled one 17.

# Evidence

host sizing check (2026-07-04)[^evidence]

[^evidence]: Field evidence
