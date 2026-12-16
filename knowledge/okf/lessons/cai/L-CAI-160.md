---
type: "IDMC Lesson"
title: "A legacy STOMP publisher must omit content-length so JMS consumers (Artemis, Qpid JMS, CAI JMS/AMQP listeners) receive a TextMessage"
description: "When a test harness plays a legacy JMS publisher over STOMP into ActiveMQ Artemis, a frame that carries a content-length header becomes a BytesMessage on the JMS side, while one without it becomes a TextMessage, which i…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-160"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A legacy STOMP publisher must omit content-length so JMS consumers (Artemis, Qpid JMS, CAI JMS/AMQP listeners) receive a TextMessage

When a test harness plays a legacy JMS publisher over STOMP into ActiveMQ Artemis, a frame that carries a content-length header becomes a BytesMessage on the JMS side, while one without it becomes a TextMessage, which is what a text/XML listener and a JMS-to-Kafka bridge process expect. With stomp.py, send with `auto_content_length=False`, persistent, to ANYCAST queues, and carry the business ids as message properties whose names are Java identifiers ([L-CAI-123](../cai/L-CAI-123.md)). Refines [L-CAI-123](../cai/L-CAI-123.md).

# Evidence

harness test proved frames go out without content-length, persistent, ANYCAST, with properties; the CAI JMS-to-Kafka bridge consumed them in the live drills (2026-10-08)[^evidence]

[^evidence]: Field evidence
