---
type: "IDMC Lesson"
title: "eventconnection stop works per event source: the other consumers of the same Kafka connection keep running"
description: "A Kafka connection with three consumers (three event sources, three consumer groups) had one event source stopped with restadmin `eventconnection/stop` (route `<conn>:<eventSource>`, IN_ACTIVE in 6.8 s): its group went…"
tags: ["cai", "fact"]
x-idmc-id: "L-CAI-147"
x-idmc-kind: "FACT"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# eventconnection stop works per event source: the other consumers of the same Kafka connection keep running

A Kafka connection with three consumers (three event sources, three consumer groups) had one event source stopped with restadmin `eventconnection/stop` (route `<conn>:<eventSource>`, IN_ACTIVE in 6.8 s): its group went EMPTY and its messages waited in Kafka, while the connection's other two event sources kept consuming with lag 0. The start (ACTIVE in 2.1 s) drained the waiting messages in 3.3 s with nothing lost. One connection can therefore hold several independently controlled listeners, for example one per warehouse, like an adapter manager that stops one adapter. Extends [L-CAI-122](../cai/L-CAI-122.md).

# Evidence

one of three event sources stopped while the other two ran; 3 messages waited and drained in 3.3 s after the start, none lost (2026-10-09)[^evidence]

[^evidence]: Field evidence
