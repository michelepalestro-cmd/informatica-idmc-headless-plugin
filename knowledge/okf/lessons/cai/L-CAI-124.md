---
type: "IDMC Lesson"
title: "Produce to Kafka from a process with the native CAI producer: record key, value and headers"
description: "Call the producer as a Service step with `serviceName=\"<conn>:<eventTarget>\"` and the input `event` = a temp field typed as the reference `<conn>:KafkaMessage`."
tags: ["cai", "recipe"]
x-idmc-id: "L-CAI-124"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Produce to Kafka from a process with the native CAI producer: record key, value and headers

Call the producer as a Service step with `serviceName="<conn>:<eventTarget>"` and the input `event` = a temp field typed as the reference `<conn>:KafkaMessage`. Set `messageKey` (the record key), `body` (the value) and `headers` in an Assignment, the headers as a sequence of `<headers><name>..</name><value>{..}</value></headers>` elements; assigning the sub-fields one by one and assigning a whole KafkaMessage element both worked. The topic comes from the producer definition on the connection.

# Evidence

2 records read back from the topic with their key and every header (2026-10-08)[^evidence]

[^evidence]: Field evidence
