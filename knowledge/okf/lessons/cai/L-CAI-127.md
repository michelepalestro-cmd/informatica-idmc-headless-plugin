---
type: "IDMC Lesson"
title: "A 4 MB XML message goes through a CAI Kafka listener, and through an AMQP-to-Kafka bridge, in about 5 s"
description: "A 19,500-line purchase-order message (4,115,335 bytes) was consumed 1.9 s after it was published, parsed with `util:parseXML` in 3.7 s, mapped to JSON and posted to two REST targets: delivered 5.3 s after its approval;…"
tags: ["cai", "perf", "423"]
x-idmc-id: "L-CAI-127"
x-idmc-kind: "PERF"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A 4 MB XML message goes through a CAI Kafka listener, and through an AMQP-to-Kafka bridge, in about 5 s

A 19,500-line purchase-order message (4,115,335 bytes) was consumed 1.9 s after it was published, parsed with `util:parseXML` in 3.7 s, mapped to JSON and posted to two REST targets: delivered 5.3 s after its approval; a 2,000-line message (423 KB) took 1.3 s. Through an AMQP-to-Kafka bridge process it first needed the bridge producer's `maxRequestSize` raised from the 1 MB default to 5,242,880 (the broker's and topic's `message.max.bytes`); then it bridged in 1.9 s and was delivered in 4.9 s. Keep the broker, topic and producer limits at or above the largest message; 4.1 MB stayed under the 5 MB payload limit documented in [L-CAI-051](../cai/L-CAI-051.md).

# Evidence

2,000-line and 19,500-line messages delivered over Kafka and over AMQP (2026-10-08)[^evidence]

[^evidence]: Field evidence
