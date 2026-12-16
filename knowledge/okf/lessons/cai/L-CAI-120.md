---
type: "IDMC Lesson"
title: "The CAI Kafka listener runs one process at a time per consumer: the next record of a partition waits until the started process ends"
description: "On a one-partition topic, a listener process with a 20 s Wait step started its records 20.5 s apart, and the offsets were committed after each."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-120"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CAI Kafka listener runs one process at a time per consumer: the next record of a partition waits until the started process ends

On a one-partition topic, a listener process with a 20 s Wait step started its records 20.5 s apart, and the offsets were committed after each. A Wait or a retry backoff inside a Kafka-started process therefore holds its partition: an unrelated record on the same partition waited about 7 s behind another record's target-outage retries. Per-key order is kept, but each consumer runs one process at a time. Keep Kafka-started processes short; make holds and approvals hand-offs (park the message in a store, end the process, republish it when it is ready) instead of long waits; bound the retry backoff; and raise `consumersCount` up to the partition count for parallelism ([L-CAI-126](../cai/L-CAI-126.md)).

# Evidence

3 records with a 20 s Wait: process starts 20.5 s apart (2026-10-08); a record held about 7 s behind retries on its partition (2026-10-08)[^evidence]

[^evidence]: Field evidence
