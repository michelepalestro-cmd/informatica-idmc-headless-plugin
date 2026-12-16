---
type: "IDMC Lesson"
title: "Measured drain rate of a CAI Kafka listener on one Secure Agent: about 30 msg/s with 3 consumers, about 47 with 6"
description: "A listener process making one REST call per message drained about 30 msg/s (peak 36) with `consumersCount=3` and about 47 msg/s (peak 61) with `consumersCount=6` on a 6-partition topic, on one Secure Agent on an 8-vCPU…"
tags: ["cai", "perf"]
x-idmc-id: "L-CAI-126"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Measured drain rate of a CAI Kafka listener on one Secure Agent: about 30 msg/s with 3 consumers, about 47 with 6

A listener process making one REST call per message drained about 30 msg/s (peak 36) with `consumersCount=3` and about 47 msg/s (peak 61) with `consumersCount=6` on a 6-partition topic, on one Secure Agent on an 8-vCPU host. 40 msg/s for 30 s kept up (peak lag 32, end-to-end p50 106 ms, p95 331 ms). Bursts of 3,000 messages at 200 msg/s queued in Kafka and cleared in 101 s with 3 consumers and 66 s with 6, with 0 lost and 0 duplicates. Bursts above the drain rate wait in the topic; scale with partitions, consumers and agents in an agent group, and size production in a proof of concept.

# Evidence

1,200 messages at 40 msg/s and two 3,000-message bursts at 200 msg/s, 0 lost, 0 duplicates (2026-10-08)[^evidence]

[^evidence]: Field evidence
