---
type: "IDMC Lesson"
title: "Catalog scanner services are heavy: switch them on only for the scan window"
description: "Metadata_Foundation_Agent (selected as 'Data Governance and Catalog') and Metadata_Platform_Service, which run on-agent catalog scans, cost several GB of RAM and a lot of CPU on a small host."
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-043"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-09-29"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-09-29"}]
stale_after: "2027-01-27"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Catalog scanner services are heavy: switch them on only for the scan window

Metadata_Foundation_Agent (selected as 'Data Governance and Catalog') and Metadata_Platform_Service, which run on-agent catalog scans, cost several GB of RAM and a lot of CPU on a small host. Select them just before a scan window, scan sources one at a time, and deselect them afterwards (MemAvailable 10.1 -> 13.8 GB and CPU PSI 16-19% -> ~10% after switching them off). Remember that each selection change also rolls engines ([L-AGENT-042](../agent/L-AGENT-042.md)).

# Evidence

Host readings before and after deselecting (2026-09-29)[^evidence]

[^evidence]: Field evidence
