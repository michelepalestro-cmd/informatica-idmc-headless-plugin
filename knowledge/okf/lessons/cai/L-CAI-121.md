---
type: "IDMC Lesson"
title: "Stopping a CAI Kafka listener resumes from the last offset auto-commit, not from the last processed record"
description: "A stop of a Kafka event source (a restadmin stop or a connection republish) does not commit the last processed offset: the listener resumes from the last auto-commit."
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-121"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# Stopping a CAI Kafka listener resumes from the last offset auto-commit, not from the last processed record

A stop of a Kafka event source (a restadmin stop or a connection republish) does not commit the last processed offset: the listener resumes from the last auto-commit. With Camel's default `autoCommitIntervalMs` of 5,000, a stop and start in the middle of a 20 msg/s stream reprocessed 63 of 600 records; with `autoCommitIntervalMs=1000` in the event source's Other Attributes, 10 of 600. Nothing was lost in either run. Make every target idempotent (message id plus revision) and set a short commit interval to shrink the replay window.

# Evidence

two mid-stream stop/start runs of 600 records at 20 msg/s: 600 of 600 delivered each, 63 and 10 records processed twice (2026-10-08)[^evidence]

[^evidence]: Field evidence
