---
type: "IDMC Lesson"
title: "A bulk ingest outlasts the 30-minute JWT: refresh by grant time, back off, checkpoint"
description: "Record ingest is one POST per record: about 98,000 records were estimated at about 2.7 hours, while the JWT dies 30 minutes after it is minted."
tags: ["mdm", "perf", "429"]
x-idmc-id: "L-MDM-033"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-08-03"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-08-03"}]
stale_after: "2026-12-01"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A bulk ingest outlasts the 30-minute JWT: refresh by grant time, back off, checkpoint

Record ingest is one POST per record: about 98,000 records were estimated at about 2.7 hours, while the JWT dies 30 minutes after it is minted. Before any bulk run: re-mint the JWT from the cached identity session at about 25 minutes or on a 401, send bounded batches with exponential backoff on 429 (an MDM ingest 429 threshold is not documented, so this is defence), keep a client-side submitted/ok/failed tally, and checkpoint so a failure resumes instead of restarting.

# Evidence

estimate plus the documented JWT lifetime (2026-08-03); plan, not executed at scale [plan][^evidence]

[^evidence]: Field evidence
