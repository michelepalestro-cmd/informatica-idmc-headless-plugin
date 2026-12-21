---
type: "IDMC Lesson"
title: "Catalog scans on the agent that also runs CDC overlapped a CDC job failure: schedule scans outside CDC load and timed test windows"
description: "On one shared agent VM, 40 minutes of CDGC catalog scans (an Oracle source and an IICS rescan) ran while a load test drove the pipeline; a Database Ingestion CDC job failed mid-window with the host load average near 35…"
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-123"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog scans on the agent that also runs CDC overlapped a CDC job failure: schedule scans outside CDC load and timed test windows

On one shared agent VM, 40 minutes of CDGC catalog scans (an Oracle source and an IICS rescan) ran while a load test drove the pipeline; a Database Ingestion CDC job failed mid-window with the host load average near 35 and had to be resumed. Run catalog scans one at a time, outside load tests and demos, and if you can, on an agent that does not also carry the CDC job. After any scan window, check CDC job status before trusting freshness numbers. Refines [L-AGENT-109](../agent/L-AGENT-109.md).

# Evidence

scans 16:11-16:51Z; CDC job FAILED 16:28Z at agent load about 35; resumed 16:55Z (2026-10-08)[^evidence]

[^evidence]: Field evidence
