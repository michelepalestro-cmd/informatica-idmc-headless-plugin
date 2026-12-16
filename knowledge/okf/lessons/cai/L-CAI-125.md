---
type: "IDMC Lesson"
title: "An idempotent CAI Kafka producer needs retries set explicitly, and a route that fails to start still publishes SUCCESS"
description: "Camel's Kafka option `retries` defaults to 0, so a producer with `enableIdempotence=true` alone fails at route start with 'Must set retries to non-zero when using the idempotent producer' while the connection publish re…"
tags: ["cai", "gotcha"]
x-idmc-id: "L-CAI-125"
x-idmc-kind: "GOTCHA"
generated: {"by": "idmc-mp/kb", "at": "2026-10-08"}
verified: [{"by": "process:idmc-field-probe", "at": "2026-10-08"}]
stale_after: "2027-02-05"
sources: [{"id": "evidence", "resource": "field probes in IDMC orgs (see Evidence)", "title": "Field evidence", "author": "process:idmc-field-probe"}]
---

# An idempotent CAI Kafka producer needs retries set explicitly, and a route that fails to start still publishes SUCCESS

Camel's Kafka option `retries` defaults to 0, so a producer with `enableIdempotence=true` alone fails at route start with 'Must set retries to non-zero when using the idempotent producer' while the connection publish reports SUCCESS. Only the agent's catalina log shows it, and callers then get 'No consumers available on endpoint: direct://<conn>_<eventTarget>'. Use `requestRequiredAcks=all&enableIdempotence=true&retries=10&maxInFlightRequest=5` and check the ProducerConfig dump in catalina (`acks = -1`, `enable.idempotence = true`, `retries = 10`). After every connection publish, grep catalina for 'Failed to start route' and send one live message.

# Evidence

a producer route failed to start after a SUCCESS publish (2026-10-08); the idempotent producer with retries ran live and its ProducerConfig was confirmed in the agent log (2026-10-08)[^evidence]

[^evidence]: Field evidence
