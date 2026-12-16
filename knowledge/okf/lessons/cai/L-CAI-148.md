---
type: "IDMC Lesson"
title: "CAI API calls per message in a listener + handler design: S x (1 + h) + d + b + r; count the runs on the CAI Monitor, not from an event ledger"
description: "One execution of a process or subprocess is one CAI API call; the connector calls inside it (REST, JDBC, a Kafka produce) add none (L-CAI-096)."
tags: ["cai", "pattern"]
x-idmc-id: "L-CAI-148"
x-idmc-kind: "PATTERN"
generated: {"by": "idmc-mp/kb", "at": "2026-10-09"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-09"}]
stale_after: "2027-02-06"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# CAI API calls per message in a listener + handler design: S x (1 + h) + d + b + r; count the runs on the CAI Monitor, not from an event ledger

One execution of a process or subprocess is one CAI API call; the connector calls inside it (REST, JDBC, a Kafka produce) add none ([L-CAI-096](../cai/L-CAI-096.md)). When each subscriber is a Kafka listener process that calls one handler subprocess, a message makes S x (1 + h) + d + b + r calls: S = the subscribers (consumer groups) that receive it, h = 1 when the handler is a separate subprocess (0 when its logic sits in the listener), d = the runs of a delivery subprocess (one per call to a target when every target call goes through it), b = 1 when a JMS-to-Kafka bridge process carries it (a cutover from JMS), r = the re-runs it needed (a retry or a reprocess). Count the runs on the CAI Monitor's run list (every process and subprocess run on the agent): a count from an event ledger in which each run writes its instance id misses every run that writes no event (delivery subprocesses, routers, pass-through listeners) and read 2 to 5 calls a message where the Monitor showed 7 to 10. Keeping the target calls and the routing inside the listener, with retries as Wait steps there, gives 1 call per subscriber, but the listener handles one record at a time per consumer ([L-CAI-120](../cai/L-CAI-120.md)), so long waits belong in a hand-off, not in the listener. Newer evidence: [L-CAI-161](../cai/L-CAI-161.md).

# Evidence

CAI Monitor run list for one business day (2026-10-09): 2,008 runs = 1,960 for 240 message revisions + 48 timer runs; the delivery subprocess ran 708 times, one per target call; the event-ledger count of the same day missed 1,016 runs that write no event[^evidence]

[^evidence]: Field evidence
