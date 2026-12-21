---
type: "IDMC Lesson"
title: "Every glossary asset create starts a CDGC 'Content Publish Task' system job"
description: "Each glossary asset created through `POST /data360/content/v1/assets` (a domain or a term, L-CDGC-050, L-CDGC-051) is followed by one CDGC system job named 'Content Publish Task' in the catalog's job list: one domain pl…"
tags: ["cdgc", "gotcha"]
x-idmc-id: "L-CDGC-153"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-03"}]
stale_after: "2027-01-31"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Every glossary asset create starts a CDGC 'Content Publish Task' system job

Each glossary asset created through `POST /data360/content/v1/assets` (a domain or a term, [L-CDGC-050](../cdgc/L-CDGC-050.md), [L-CDGC-051](../cdgc/L-CDGC-051.md)) is followed by one CDGC system job named 'Content Publish Task' in the catalog's job list: one domain plus 45 terms made 46 jobs. Batch glossary loads, expect the job list to fill while they run, keep these jobs out of alerts that watch catalog jobs, and count them where your job budget reads catalog jobs. They are not in the v2 activity log ([L-IPU-055](../ipu-licensing/L-IPU-055.md)), and whether they count toward a monthly job cap is untested.

# Evidence

One domain and 45 terms created over the content API made 46 Content Publish Task jobs in the catalog job list (2026-10-03)[^evidence]

[^evidence]: Field evidence
