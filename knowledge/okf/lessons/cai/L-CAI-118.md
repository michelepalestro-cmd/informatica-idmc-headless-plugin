---
type: "IDMC Lesson"
title: "Event-bound (listener) process XML, and what a Kafka event carries"
description: "Bind a process to an event source in its deployment: `<deployment><targetLocation><agent name></targetLocation><event eventSource=\"<conn>:<eventSource>\"/></deployment>`, and declare the input `<parameter name=\"event\" ty…"
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-118"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Event-bound (listener) process XML, and what a Kafka event carries

Bind a process to an event source in its deployment: `<deployment><targetLocation><agent name></targetLocation><event eventSource="<conn>:<eventSource>"/></deployment>`, and declare the input `<parameter name="event" type="reference">` with the options `referenceTo` = `<conn>:KafkaMessage` (or `<conn>:AMQPMessage`), `required`, `isCopy` and `guid` = the connection's GUID. A Kafka event carries `body` (a string for contentFormat TEXT), `headers` as repeated `<headers><name>..</name><value>..</value></headers>` elements without a namespace (read one with `string(($input.event/headers[name = '<header>']/value)[1])`), `topic` and `partitionId`; `messageKey` stays EMPTY on consume, so send the business key and the message id as headers.

# Evidence

2 records consumed and their headers read with that XPath (2026-10-08); listener processes in production for hours (2026-10-08)[^evidence]

[^evidence]: Field evidence
