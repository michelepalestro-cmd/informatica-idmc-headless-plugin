---
type: "IDMC Lesson"
title: "Size a Linux Secure Agent that runs DI, Data Quality, CDC, the CAI process engine and catalog scans at 16 GB, not 8 GB"
description: "One Linux agent carrying Data Integration (including Structure Parser jobs with a 3 GB DTM heap), the Data Quality service, Database Ingestion CDC, the CAI process engine (about 1.8 GB resident) and the metadata/catalog…"
tags: ["agent", "perf"]
x-idmc-id: "L-AGENT-109"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-19"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-19"}]
stale_after: "2027-02-16"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Size a Linux Secure Agent that runs DI, Data Quality, CDC, the CAI process engine and catalog scans at 16 GB, not 8 GB

One Linux agent carrying Data Integration (including Structure Parser jobs with a 3 GB DTM heap), the Data Quality service, Database Ingestion CDC, the CAI process engine (about 1.8 GB resident) and the metadata/catalog services used 6.5 of 7.9 GB and was OOM-killed on an 8 GB host; on a 16 GB host the same workload used about 10 GB with 0 OOM. With 2 vCPU, catalog scans saturate the CPU: run scans one at a time and outside timed demos ([L-CDGC-045](../cdgc/L-CDGC-045.md)). Moving the agent to the bigger host was an install-directory copy ([L-AGENT-102](../agent/L-AGENT-102.md)). Refines [L-AGENT-053](../agent/L-AGENT-053.md). Newer evidence: [L-AGENT-123](../agent/L-AGENT-123.md).

# Evidence

OOM on the 8 GB host; 10/10 engines RUNNING with ~7 GB free on the 16 GB host (2026-10-19)[^evidence]

[^evidence]: Field evidence
