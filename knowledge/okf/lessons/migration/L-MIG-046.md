---
type: "IDMC Lesson"
title: "Validate every lane in the target before the cutover, with exact counts"
description: "Run each lane once in the target, announced, with the matching source schedule paused for that window."
tags: ["migration", "process"]
x-idmc-id: "L-MIG-046"
x-idmc-kind: "PROCESS"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Validate every lane in the target before the cutover, with exact counts

Run each lane once in the target, announced, with the matching source schedule paused for that window. Compare per table the run's applied rows, the warehouse COUNT(*) and the source count as of the task's read time (so live inserts do not create false deltas); compare marts with the baseline and explain every delta; run the smoke checks and end-to-end stories and classify each failure as migration regression or unrelated change. Imported tasks keep their original targets, so a validation run may write production tables unless retargeted first.

# Evidence

landing 14/14 exact; marts 25/30 identical plus 5 explained; stories 8/9 (the miss was an app change); a 62-task taskflow ran 21.6 min vs 24.5 min in the source (2026-09-28)[^evidence]

[^evidence]: Field evidence
