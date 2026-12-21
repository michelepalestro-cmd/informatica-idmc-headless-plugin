---
type: "IDMC Lesson"
title: "Documented MDM SaaS caps and job queueing thresholds"
description: "CSV import: 100 MB and 100,000 rows."
tags: ["mdm", "law", "500"]
x-idmc-id: "L-MDM-034"
x-idmc-kind: "LAW"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Documented MDM SaaS caps and job queueing thresholds

CSV import: 100 MB and 100,000 rows. Search results and export: 10,000. Reports: 500 rows. Ingress and egress jobs queue once 25 run concurrently on a pod or 5 in an org. Step queueing: ingress load above 1,000 records, transform above 100,000, index for search above 10,000, generate match keys above 5,000; egress stage above 1,000. Match results of a match-and-export run expire 4 days after the Release The Job step. Rejected records are kept 7 days. There is no documented "1,000 addresses per call" limit for MDM (that figure belongs to address verification).

# Evidence

Customer 360 guide pp.65, 168, 247 and the match-and-export chapter; verified against the docs (2026-08-03) [doc][^evidence]

[^evidence]: Field evidence
