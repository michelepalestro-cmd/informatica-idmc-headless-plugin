---
type: "IDMC Lesson"
title: "A free event stack for CAI listener demos on one VM: single-node KRaft Kafka, ActiveMQ Artemis, PostgreSQL and a Kafka console, all on localhost beside the Secure Agent"
description: "Compose these on the agent's VM: `apache/kafka-native:4.1.0` (single-node KRaft, no ZooKeeper), `apache/activemq-artemis:2.42.0-alpine` (AMQP 5672 and core 61616 for the JMS/AMQP side), `postgres:16-alpine` for a ledger…"
tags: ["environment-ops", "recipe"]
x-idmc-id: "L-ENV-131"
x-idmc-kind: "RECIPE"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# A free event stack for CAI listener demos on one VM: single-node KRaft Kafka, ActiveMQ Artemis, PostgreSQL and a Kafka console, all on localhost beside the Secure Agent

Compose these on the agent's VM: `apache/kafka-native:4.1.0` (single-node KRaft, no ZooKeeper), `apache/activemq-artemis:2.42.0-alpine` (AMQP 5672 and core 61616 for the JMS/AMQP side), `postgres:16-alpine` for a ledger, and `redpandadata/console` for topics, partitions, consumer-group lag and message headers/key/value. Publish every service on 127.0.0.1 only, so the CAI event sources on the same agent connect locally (the Kafka connection and its processes must run on the same agent), and put any human-facing console behind a reverse proxy with basic auth. Keep data directories on the data disk owned by the container uids (Kafka 1000, Artemis 1001). In customer material, say that one node is a demo shape, not the 3-replica production design.

# Evidence

stack up in under 1 minute; CAI listeners consumed from it for days; 600/600 delivered through a mid-stream listener restart (2026-10-08)[^evidence]

[^evidence]: Field evidence
