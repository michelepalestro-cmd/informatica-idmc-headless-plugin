---
type: "IDMC Lesson"
title: "The CAI AMQP connector drops JMS properties whose names are not Java identifiers, unless the connection's Query Parameters carry jms.validatePropertyNames=false"
description: "Qpid JMS, under the CAI AMQP connector, leaves out of the event headers every application property whose name is not a valid Java identifier (a hyphen or a dot, as in `msg-id` or `msg.id`); identifier names such as `msg…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-123"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# The CAI AMQP connector drops JMS properties whose names are not Java identifiers, unless the connection's Query Parameters carry jms.validatePropertyNames=false

Qpid JMS, under the CAI AMQP connector, leaves out of the event headers every application property whose name is not a valid Java identifier (a hyphen or a dot, as in `msg-id` or `msg.id`); identifier names such as `msg_id` arrive. Set the connection's `Query Parameters` attribute to `jms.validatePropertyNames=false` (it is appended to the Qpid connection URI) and the hyphenated names arrive unchanged. Without it, read the ids from the message body or ask the publisher for identifier-style names. Newer evidence: [L-CAI-160](../cai/L-CAI-160.md).

# Evidence

hyphenated properties missing and identifier names present on the first probe (2026-10-08); with the parameter the publisher's hyphenated properties arrived and were copied to Kafka headers (2026-10-08)[^evidence]

[^evidence]: Field evidence
