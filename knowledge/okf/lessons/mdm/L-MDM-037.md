---
type: "IDMC Lesson"
title: "A match-and-merge run took 16-25 minutes regardless of size"
description: "One run over 10 records took 25 min 16 s; runs took about 16-25 minutes whatever the row count (match-engine warm-up)."
tags: ["mdm", "perf"]
x-idmc-id: "L-MDM-037"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-07-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-07-09"}]
stale_after: "2026-11-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A match-and-merge run took 16-25 minutes regardless of size

One run over 10 records took 25 min 16 s; runs took about 16-25 minutes whatever the row count (match-engine warm-up). Budget that time in demos and schedules, and do not read a slow small run as a failure.

# Evidence

job detail in the Business 360 Console (2026-07-09)[^evidence]

[^evidence]: Field evidence
