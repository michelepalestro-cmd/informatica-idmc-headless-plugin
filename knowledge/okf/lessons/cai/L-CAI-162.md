---
type: "IDMC Lesson"
title: "Documented CAI limits to check before a design: Kafka on the Cloud Server only on AWS pods, Kafka connection and processes on the same agent, no step retry policy, fault alerts need Suspend on Fault, no cron schedules"
description: "From the CAI guides (Kafka Connector April 2025, Design and Monitor April 2026): the Kafka connector on the Cloud Server is supported only on AWS-hosted pods, and on a Secure Agent the Kafka connection and the processes…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-162"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-12"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-12"}]
stale_after: "2027-02-09"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Documented CAI limits to check before a design: Kafka on the Cloud Server only on AWS pods, Kafka connection and processes on the same agent, no step retry policy, fault alerts need Suspend on Fault, no cron schedules

From the CAI guides (Kafka Connector April 2025, Design and Monitor April 2026): the Kafka connector on the Cloud Server is supported only on AWS-hosted pods, and on a Secure Agent the Kafka connection and the processes that use it must run on the same agent; header values arrive as strings, and offset/commit behavior is set only through extra Camel consumer properties. A Designer step has no retry-count or backoff setting: a retry is a Wait step plus a Jump (BPEL has a Retry-Policy Service). An email or custom service on process fault fires only for processes with Suspend on Fault, and a suspended process resumes from the faulted step. Schedules offer Once, Intraday, Daily, Weekly and Monthly with a time zone and default to 'skip if previous still running'; there are no cron expressions and the scheduler keeps no run history. Documented, not lab-tested, except that [L-CAI-142](../cai/L-CAI-142.md) shows agent schedules not firing. Refines [L-CAI-051](../cai/L-CAI-051.md).

# Evidence

Kafka guide pp.8, 13, 15-16; Design guide pp.209, 241; Monitor guide pp.34, 59, 61 (docs read 2026-10-12)[^evidence]

[^evidence]: Field evidence
